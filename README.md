Method,Endpoint,Description,Request Body,Success Code,Error Codes

PUT,/create_account, Created a new bank account.,"name, account_no, amount (initial balance, ≥0)",201 (Created),"400 (Invalid fields), 409 (Conflict - Account exists)"

GET,/account/<account_no>,"Retrieves account details (name, current balance).",None,200 (OK),404 (Not Found)

GET,/accounts,Returns a list of all active accounts and their balances.,None,200 (OK),N/A

GET,/account/<account_no>/history,Retrieves the chronological transaction history for a specific account.,None,200 (OK),404 (Not Found)

POST,/transfer,Executes a transfer of funds between two existing accounts.,"from_account, to_account, amount (positive)",200 (OK),"400 (Invalid amount, Insufficient funds, Same account transfer), 404 (Account not found)"