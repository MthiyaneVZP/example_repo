/**
 * Water Bill Calculator
 * Tariff tiers (per kilolitre / kL):
 *   Tier 1 :  0    – 6 kL    → R15.73 / kL
 *   Tier 2 :  6    – 10.5 kL → R22.35 / kL
 *   Tier 3 :  10.5 – 35 kL   → R31.77 / kL
 *   Tier 4 :  35+  kL        → R69.76 / kL
 *
 * Indigent households: Tiers 1 & 2 are free; only pay Tiers 3 & 4.
 */

// ── Tariff configuration ─────────────────────────────────────────────────────
const TIERS = [
  { label: "Tier 1", upTo: 6,    ratePerKL: 15.73 },
  { label: "Tier 2", upTo: 10.5, ratePerKL: 22.35 },
  { label: "Tier 3", upTo: 35,   ratePerKL: 31.77 },
  { label: "Tier 4", upTo: Infinity, ratePerKL: 69.76 },
];

// ── Core calculation ──────────────────────────────────────────────────────────

/**
 * Break total kL consumed into tier buckets and return a cost breakdown.
 * @param {number}  kilolitres    - Total consumption in kL
 * @param {boolean} isIndigent    - true = Tiers 1 & 2 are free
 * @returns {{ breakdown: Array, totalRands: number }}
 */
function calculateWaterBill(kilolitres, isIndigent) {
  if (typeof kilolitres !== "number" || kilolitres < 0) {
    throw new RangeError("Consumption must be a non-negative number.");
  }

  let remaining = kilolitres;
  let previousBoundary = 0;
  let totalRands = 0;
  const breakdown = [];

  for (let i = 0; i < TIERS.length; i++) {
    const tier = TIERS[i];

    // How many kL fall into this tier?
    const tierCapacity = tier.upTo - previousBoundary;
    const consumed = Math.min(remaining, tierCapacity);

    if (consumed <= 0) {
      previousBoundary = tier.upTo;
      continue;
    }

    // Indigent households receive Tiers 1 & 2 at no charge
    const tierIndex = i + 1; // 1-based
    const isFree = isIndigent && tierIndex <= 2;
    const cost = isFree ? 0 : consumed * tier.ratePerKL;

    breakdown.push({
      tier:        tier.label,
      consumed:    consumed,
      ratePerKL:   tier.ratePerKL,
      free:        isFree,
      cost:        cost,
    });

    totalRands += cost;
    remaining  -= consumed;
    previousBoundary = tier.upTo;

    if (remaining <= 0) break;
  }

  return { breakdown, totalRands };
}

// ── Display helper ────────────────────────────────────────────────────────────

/**
 * Format a number as South-African Rands and cents.
 * @param {number} amount
 * @returns {string}  e.g. "R 1 234.56"
 */
function formatRands(amount) {
  return "R " + amount.toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, " ");
}

/**
 * Print a formatted bill summary to the console.
 * @param {number}  kilolitres
 * @param {boolean} isIndigent
 */
function printBill(kilolitres, isIndigent) {
  console.log("\n══════════════════════════════════════════");
  console.log("          WATER BILL STATEMENT            ");
  console.log("══════════════════════════════════════════");
  console.log(`Consumption : ${kilolitres.toFixed(3)} kL`);
  console.log(`Household   : ${isIndigent ? "Indigent (Tiers 1 & 2 free)" : "Standard"}`);
  console.log("──────────────────────────────────────────");

  const { breakdown, totalRands } = calculateWaterBill(kilolitres, isIndigent);

  breakdown.forEach(row => {
    const note = row.free ? " [FREE – indigent]" : "";
    console.log(
      `${row.tier.padEnd(7)} | ${row.consumed.toFixed(3).padStart(8)} kL` +
      ` @ R${row.ratePerKL.toFixed(2)}/kL` +
      ` = ${formatRands(row.cost)}${note}`
    );
  });

  console.log("──────────────────────────────────────────");
  console.log(`TOTAL DUE   : ${formatRands(totalRands)}`);
  console.log("══════════════════════════════════════════\n");
}

// ── Interactive CLI (Node.js) ─────────────────────────────────────────────────
/* ----------------------------------------------------------------
   Run this file in Node.js:   node waterBill.js
   It will prompt you in the terminal for:
     1. Litres consumed
     2. Whether the household is indigent
   ---------------------------------------------------------------- */
if (typeof require !== "undefined" && require.main === module) {
  const readline = require("readline");
  const rl = readline.createInterface({
    input:  process.stdin,
    output: process.stdout,
  });

  rl.question("Enter the number of LITRES used: ", (litresInput) => {
    const litres = parseFloat(litresInput);

    if (isNaN(litres) || litres < 0) {
      console.error("❌  Invalid input. Please enter a positive number.");
      rl.close();
      return;
    }

    // Convert litres → kilolitres (1 kL = 1 000 L)
    const kilolitres = litres / 1000;

    rl.question(
      "Is this an indigent household? (yes / no): ",
      (answer) => {
        const isIndigent = answer.trim().toLowerCase().startsWith("y");
        printBill(kilolitres, isIndigent);
        rl.close();
      }
    );
  });
}

// ── Exports (for use in other modules / browser scripts) ─────────────────────
if (typeof module !== "undefined") {
  module.exports = { calculateWaterBill, printBill, formatRands, TIERS };
}
