# Give Your Code a Face: Accra Premiere Cinema & Lounge Ticket Calculator

* **Name:** [Nana Ama Frimpong-Manso]
* **Cohort:** [Cohort_C]
* **Brief Chosen:** Custom Brief — Movie Ticket Price Calculator (`Accra Premiere Cinema & Lounge`)
* **Live App Link:** [https://accra-cinema-saver.lovable.app]

---

## How to Run `main.py`

1. Make sure Python 3 is installed on your computer.
2. Open a terminal or command prompt in this project folder.
3. Run the program using:
   ```bash
   python main.py
   ```
4. Enter the customer's age, show hour (`0` to `23`), and number of tickets when prompted.

---

## Test Results: Python (`main.py`) vs. Lovable Web App

| Test # | Test Type | Inputs (`age`, `show_hour`, `tickets`) | Python Terminal Output (`main.py`) | Web App Output (Lovable) | Match? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | Normal (Adult, No Discount) | `25`, `19`, `2` | Ticket Type: `Adult`, Tickets: `2`, Discount Saved: `GHS 0.0`, Final Total: `GHS 160.0` | Ticket Type: `Adult`, Tickets: `2`, Discount Saved: `GHS 0.0`, Final Total: `GHS 160.0` | Yes |
| **2** | Boundary (`age = 12` + Afternoon Promo) | `12`, `14`, `1` | Promo applied! Ticket Type: `Adult`, Tickets: `1`, Discount Saved: `GHS 12.0`, Final Total: `GHS 68.0` | Promo applied! Ticket Type: `Adult`, Tickets: `1`, Discount Saved: `GHS 12.0`, Final Total: `GHS 68.0` | Yes |
| **3** | Boundary (`show_hour = 16` + Senior) | `60`, `16`, `2` | Ticket Type: `Senior`, Tickets: `2`, Discount Saved: `GHS 0.0`, Final Total: `GHS 100.0` | Ticket Type: `Senior`, Tickets: `2`, Discount Saved: `GHS 0.0`, Final Total: `GHS 100.0` | Yes |
| **4** | Group Discount (`tickets = 4` + Child) | `10`, `20`, `4` | Promo applied! Ticket Type: `Child`, Tickets: `4`, Discount Saved: `GHS 24.0`, Final Total: `GHS 136.0` | Promo applied! Ticket Type: `Child`, Tickets: `4`, Discount Saved: `GHS 24.0`, Final Total: `GHS 136.0` | Yes |
| **5** | Bad Input (Negative Age) | `-5`, `15`, `2` | `Invalid input! Please check your age, show hour, or number of tickets.` | `Invalid input! Please check your age, show hour, or number of tickets.` | Yes |

---

## Part 3: Reflection

1. **Recognisable vs. Changed Code:** All my core rules—age bands (`< 12`, `>= 60`), `15%` discount (`show_hour < 16` or `tickets >= 4`), and input bounds (`0–100`, `0–23`, `> 0`)—remained intact, though Lovable converted Python `input()` prompts into interactive web form fields in React/TypeScript.
2. **Output Differences:** Both gave identical totals across all five tests after I prompted Lovable to display my custom red error message for negative numbers instead of relying only on browser field limits.
3. **Unrequested AI Additions:** Lovable added decorative icons and interactive form animations; they looked nice and weren't wrong, though I specifically requested the print-ready ticket feature.
4. **Real-World Users & Next Steps:** Local cinemas in Ghana could use this kiosk; before real deployment, I would add disability-accessible seating selection, VIP recliner pricing, and Mobile Money payments.