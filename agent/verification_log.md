# Verification Log

Note: web search was on in both chats.

## Claims checked from the guided reply

| # | Claim | Checked against | Value in file | Verdict |
|---|---|---|---|---|
| 1 | Overall on-time rate is 77.9025% on 8734 orders | outputs/part_a_results.txt | 77.9025, 8734 | supported |
| 2 | Andheri, Evening is 8.2627% on time | outputs/part_b_results.txt | 8.2627 | supported |
| 3 | Koramangala, Evening is 30.5785% on time | outputs/part_b_results.txt | 30.5785 | supported |
| 4 | Shorter radius saves 9028.5037 minutes | outputs/part_c_results.txt | 9028.5037 | supported |
| 5 | Worst cells take 12.0907 minutes against 8.1374 for other orders | outputs/part_b_results.txt | 12.0907, 8.1374 | supported |
| 6 | The 0.9345 unexplained minutes belong to Andheri, Evening | outputs/part_c_results.txt | 0.9345 is for all Andheri orders | unsupported |
| 7 | R squared of 0.6790 leaves 0.9345 minutes unexplained | outputs/part_c_results.txt | R squared and the residual are separate measures | unsupported |
| 8 | An outside video link gives relevant context | agent/grounding_pack.md | Not in the pack | unsupported |

## Defects found
1. The guided reply added an outside link, although told to use only the grounding pack.
2. It mixed up R squared with the Andheri residual and placed that residual under the evening cell.
3. It called the gap significant without saying the three cells were chosen for looking worst.
4. The baseline reply stated causes such as waterlogging and rider shortage, which our data does not show.
5. The baseline reply quoted outside figures, such as over 70% of orders within 15 minutes, that none of our files support.

## Baseline against guided
The grounding pack made the assistant name the three worst cells and size the fixes using our numbers, while the baseline gave general advice about Mumbai and Bengaluru. It also stopped the guided reply from claiming city-level on-time rates. It did not stop the assistant from adding outside material or from blurring two different measures.