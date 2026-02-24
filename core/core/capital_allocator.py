class CapitalAllocator:

    def __init__(self, risk_engine):
        self.risk_engine = risk_engine

    # ----------------------------------
    # Dynamic capital allocation
    # ----------------------------------
    def allocate(self):

        # Default allocation
        systematic = 80
        opportunity = 20

        # Defensive mode
        if self.risk_engine.defensive_mode:
            systematic = 50
            opportunity = 10

        # Hard halt mode
        if self.risk_engine.hard_halt:
            systematic = 0
            opportunity = 0

        return systematic, opportunity