class LoanRepository:
    def __init__(self):
        self._loans = []
        self._id_counter = 1

    def create_loan(self, loan_data):
        loan = loan_data.copy()
        loan["id"] = self._id_counter
        self._id_counter += 1
        self._loans.append(loan)
        return loan

    def get_all_loans(self):
        return self._loans

    def get_loan_by_id(self, loan_id: int):
        for loan in self._loans:
            if loan["id"] == loan_id:
                return loan
        return None

    def update_loan(self, loan_id: int, updated_data: dict):
        loan = self.get_loan_by_id(loan_id)
        if loan:
            loan.update(updated_data)
        return loan