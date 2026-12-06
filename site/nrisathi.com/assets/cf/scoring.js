/**
 * Standard Indian Credit Card Forex Fee Benchmark:
 * 3.5% bank markup + 18% GST on the markup = 4.13% effective drag.
 */
const STANDARD_FOREX_EFFECTIVE_RATE = 0.035 * 1.18; // 4.13%
const DOMESTIC_LOUNGE_VALUE_INR = 1000;
const INTL_LOUNGE_VALUE_INR = 2200;
function estimateMonthlySpend(band) {
    switch (band) {
        case "under_15k":
            return 10000;
        case "15k_to_35k":
            return 25000;
        case "35k_to_75k":
            return 55000;
        case "above_75k":
            return 100000;
    }
}
function estimateAnnualVisits(freq) {
    switch (freq) {
        case "domestic_occasional":
            return { domestic: 3, intl: 0 };
        case "domestic_frequent":
            return { domestic: 10, intl: 1 };
        case "intl_occasional":
            return { domestic: 4, intl: 2 };
        case "intl_frequent":
            return { domestic: 10, intl: 8 };
    }
}
export function computeValueBreakdown(card, input) {
    const monthlySpend = estimateMonthlySpend(input.monthlySpendBand);
    const quarterlySpend = monthlySpend * 3;
    const { domestic: neededDom, intl: neededIntl } = estimateAnnualVisits(input.travelFrequency);
    // Check whether user's actual spending realistically unlocks the card's lounge threshold
    const meetsMonthlyRule = card.loungeSpendMonthly === 0 || monthlySpend >= card.loungeSpendMonthly;
    const meetsQuarterlyRule = card.loungeSpendQuarterly === 0 || quarterlySpend >= card.loungeSpendQuarterly;
    // Special check: Niyo Global SBM requires ₹50K/qtr *international* spend
    const niyoIntlSpendRuleMet = card.slug !== "niyo-global-sbm" || input.annualIntlSpend / 4 >= 50000;
    const loungeUnlockedByUserSpend = meetsMonthlyRule && meetsQuarterlyRule && niyoIntlSpendRuleMet;
    const usableDom = loungeUnlockedByUserSpend
        ? Math.min(neededDom, card.domesticLoungesYr)
        : 0;
    // Note: ixigo AU's 1 international Priority Pass visit is not blocked by domestic quarterly spend
    const usableIntl = card.slug === "ixigo-au-visa" || card.loungeGateDomesticOnly
        ? Math.min(neededIntl, card.intlLoungesYr)
        : loungeUnlockedByUserSpend
            ? Math.min(neededIntl, card.intlLoungesYr)
            : 0;
    const standardCardForexCost = Math.round(input.annualIntlSpend * STANDARD_FOREX_EFFECTIVE_RATE);
    const thisCardForexCost = Math.round(input.annualIntlSpend * (card.forexMarkupPct / 100) * 1.18);
    const annualForexSavings = Math.max(0, standardCardForexCost - thisCardForexCost);
    const estimatedLoungeValue = usableDom * DOMESTIC_LOUNGE_VALUE_INR + usableIntl * INTL_LOUNGE_VALUE_INR;
    // Account for annual fee waiver if user's annual spend crosses the threshold
    const estimatedAnnualSpend = monthlySpend * 12 + input.annualIntlSpend;
    const feeWaived = card.feeWaiverSpend != null && estimatedAnnualSpend >= card.feeWaiverSpend;
    const annualFeeWithGst = feeWaived ? 0 : Math.round(card.annualFee * 1.18);
    const netAnnualValue = annualForexSavings + estimatedLoungeValue - annualFeeWithGst;
    return {
        standardCardForexCost,
        thisCardForexCost,
        annualForexSavings,
        estimatedDomesticVisitsUsed: usableDom,
        estimatedIntlVisitsUsed: usableIntl,
        estimatedLoungeValue,
        annualFeeWithGst,
        netAnnualValue,
        loungeUnlockedByUserSpend,
    };
}
/**
 * Deterministic Monzy-Style Scoring Engine
 * 1) Applies strict eligibility/profile filtering
 * 2) Scores each candidate on Forex Fit, Real Lounge Unlockability, Net ₹ Value, and Fee Fit
 * 3) Builds personalized reasoning + honest fine-print warnings
 */
export function rankCards(cards, input) {
    // Step 1: Hard Eligibility Filter
    let eligible = cards.filter((card) => {
        if (input.applicantProfile === "student_or_no_cibil" ||
            input.primaryGoal === "fd_backed") {
            return card.cardType === "fd_backed";
        }
        if (input.applicantProfile === "nri_abroad") {
            return card.nriEligible;
        }
        return true;
    });
    if (eligible.length === 0) {
        eligible = cards;
    }
    // Soft fee filter: if user insists on LTF only, prefer ₹0 cards when available
    if (input.feePreference === "ltf_only") {
        const ltfCards = eligible.filter((c) => c.annualFee === 0);
        if (ltfCards.length > 0) {
            eligible = ltfCards;
        }
    }
    else if (input.feePreference === "mid_fee_ok") {
        const affordable = eligible.filter((c) => c.annualFee <= 3500);
        if (affordable.length > 0) {
            eligible = affordable;
        }
    }
    const { domestic: neededDom, intl: neededIntl } = estimateAnnualVisits(input.travelFrequency);
    // Step 2: Weighted Scoring (0–100)
    const scored = eligible.map((card) => {
        const vb = computeValueBreakdown(card, input);
        let score = 0;
        // A) Forex Score (0 - 30 pts)
        const wantsForex = input.primaryGoal === "zero_forex" ||
            input.primaryGoal === "both_travel" ||
            input.travelFrequency === "intl_occasional" ||
            input.travelFrequency === "intl_frequent";
        if (card.forexMarkupPct === 0) {
            score += wantsForex ? 30 : 22;
        }
        else if (card.forexMarkupPct <= 1.0) {
            score += wantsForex ? 22 : 18;
        }
        else {
            score += 5;
        }
        // B) Lounge Fit & Spend-Gate Realism Score (0 - 35 pts)
        const wantsLounge = input.primaryGoal === "lounge_access" ||
            input.primaryGoal === "both_travel";
        if (wantsLounge) {
            const domCoverage = neededDom > 0 ? Math.min(1, vb.estimatedDomesticVisitsUsed / neededDom) : 1;
            const intlCoverage = neededIntl > 0 ? Math.min(1, vb.estimatedIntlVisitsUsed / neededIntl) : 1;
            if (neededIntl >= 2) {
                score += Math.round(domCoverage * 14 + intlCoverage * 21);
            }
            else {
                score += Math.round(domCoverage * 30 + intlCoverage * 5);
            }
            // Penalize cards whose lounge rule is locked out by the user's monthly spend
            if ((card.domesticLoungesYr > 0 || card.intlLoungesYr > 0) &&
                !vb.loungeUnlockedByUserSpend) {
                score -= 12;
            }
        }
        else {
            // Pure zero-forex or FD-backed user: lounges are a nice bonus
            score += vb.estimatedDomesticVisitsUsed > 0 || vb.estimatedIntlVisitsUsed > 0 ? 22 : 16;
        }
        // C) Net Annual Rupee Value Score (0 - 25 pts)
        if (vb.netAnnualValue >= 15000)
            score += 25;
        else if (vb.netAnnualValue >= 8000)
            score += 21;
        else if (vb.netAnnualValue >= 4000)
            score += 17;
        else if (vb.netAnnualValue >= 1500)
            score += 13;
        else if (vb.netAnnualValue >= 0)
            score += 8;
        else
            score += 2; // Fee exceeds calculated value
        // D) Fee Simplicity & Friction Bonus (0 - 10 pts)
        if (card.annualFee === 0) {
            score += 10;
        }
        else if (input.feePreference === "premium_ok" && vb.netAnnualValue > 6000) {
            score += 8;
        }
        else if (card.annualFee <= 1000) {
            score += 6;
        }
        else {
            score += 3;
        }
        const clampedScore = Math.max(52, Math.min(98, score));
        // Step 3: Build Dynamic, Human-Readable Reasoning ("Why It Fits You")
        const whyItFits = [];
        if (card.forexMarkupPct === 0 && input.annualIntlSpend > 0) {
            whyItFits.push(`Saves you ₹${vb.annualForexSavings.toLocaleString("en-IN")}/year on ₹${input.annualIntlSpend.toLocaleString("en-IN")} international spend (0% markup vs 4.13% on regular bank cards).`);
        }
        else if (card.forexMarkupPct > 0) {
            whyItFits.push(`Ultra-low ${card.forexMarkupPct}% forex markup saves ₹${vb.annualForexSavings.toLocaleString("en-IN")}/year compared to standard 3.5%+GST cards.`);
        }
        if (vb.estimatedIntlVisitsUsed > 0 && vb.estimatedDomesticVisitsUsed > 0) {
            whyItFits.push(`Covers both sides of your trips: ~${vb.estimatedDomesticVisitsUsed} domestic + ~${vb.estimatedIntlVisitsUsed} international lounge visits/year (worth ~₹${vb.estimatedLoungeValue.toLocaleString("en-IN")}).`);
        }
        else if (vb.estimatedDomesticVisitsUsed > 0) {
            whyItFits.push(card.domesticLoungesYr === 999
                ? `Your spending band unlocks unlimited domestic airport lounges (est. ₹${vb.estimatedLoungeValue.toLocaleString("en-IN")}/year value).`
                : `Unlocks ~${vb.estimatedDomesticVisitsUsed} domestic airport lounge visits/year matching your travel frequency.`);
        }
        else if (vb.estimatedIntlVisitsUsed > 0) {
            whyItFits.push(`Gives you ~${vb.estimatedIntlVisitsUsed} international lounge visits/year outside India.`);
        }
        if (card.cardType === "fd_backed") {
            whyItFits.push(`Guaranteed FD-backed approval (min ₹${card.minFdInr.toLocaleString("en-IN")} FD) — no CIBIL score or Indian salary slips required.`);
        }
        else if (card.annualFee === 0) {
            whyItFits.push(`True Lifetime Free (₹0 joining & ₹0 annual fee), so your forex savings are never eaten up by renewal charges.`);
        }
        else {
            whyItFits.push(`Even after the ₹${vb.annualFeeWithGst.toLocaleString("en-IN")} fee (incl. GST), your projected net gain is ₹${vb.netAnnualValue.toLocaleString("en-IN")}/year.`);
        }
        // Step 4: Personalized "The Catch" Warnings
        const personalizedCatches = [...card.catches];
        if (!vb.loungeUnlockedByUserSpend && card.loungeSpendMonthly > 0) {
            personalizedCatches.unshift(`Heads up: Your selected monthly spend is below this card's ₹${card.loungeSpendMonthly.toLocaleString("en-IN")}/cycle threshold, so complimentary domestic lounges won't unlock unless you route more spend here.`);
        }
        if (!vb.loungeUnlockedByUserSpend && card.loungeSpendQuarterly > 0) {
            personalizedCatches.unshift(`Heads up: Complimentary lounge access requires ₹${card.loungeSpendQuarterly.toLocaleString("en-IN")}/quarter spend — verify you will hit this before relying on it at the airport.`);
        }
        return {
            card,
            matchScore: clampedScore,
            whyItFits: whyItFits.slice(0, 3),
            personalizedCatches: personalizedCatches.slice(0, 3),
            valueBreakdown: vb,
        };
    });
    // Sort by Match Score desc, then Net Annual Value desc
    scored.sort((a, b) => {
        if (b.matchScore !== a.matchScore)
            return b.matchScore - a.matchScore;
        return b.valueBreakdown.netAnnualValue - a.valueBreakdown.netAnnualValue;
    });
    return scored;
}
