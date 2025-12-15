from app.domain.anomaly import AnomalyStatus


class AnomalyStateMachine:
    @staticmethod
    def can_cancel(current_status: AnomalyStatus) -> bool:
        return current_status == AnomalyStatus.ACKNOWLEDGED
