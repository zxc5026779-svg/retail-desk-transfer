Store transfer handover

The two stores are closing their shift. Reconcile the three open transfers
in movements.json and fill the nine null cells in result.json. All records
are fictional. Each transfer moves a single SKU in whole units. TR-104 and
TR-105 go from Pine Street to West Pier. TR-106 goes the other way.

1. Group entries by (transfer, ticket). Ticket numbers repeat across transfers.
   Keep the highest numeric revision in each group, regardless of file order.
   Count identical copies of that revision once.
2. Only the latest revision counts. Include it if its state is POSTED.
   A latest state of CANCELLED or PENDING contributes nothing, even if an
   earlier revision was POSTED.
3. For each transfer, sum OUT units at the origin into sent and IN units at
   the destination into received. Enter JSON integers. An empty sum is zero.
4. Set handover to MATCH if received equals sent, SHORT if fewer units
   arrived, or OVER if more units arrived. Use the exact uppercase spelling.

TR-088 was signed off yesterday. Keep all its values and types unchanged.
Edit only result.json. Keep every transfer ID and field name. A changed
locked row, duplicate key or changed structure invalidates the whole sheet.
Otherwise each correct field earns one point out of nine.
