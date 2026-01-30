from datetime import datetime
from typing import Optional

class Anamnese:
    """Entidade pura que representa o registro clínico do paciente."""
    def __init__(
        self, 
        paciente_id: int, 
        queixa_principal: str, 
        historico_doenca: str,
        id: Optional[int] = None,
        criado_em: datetime = datetime.now()
    ):
        self.id = id
        self.paciente_id = paciente_id
        self.queixa_principal = queixa_principal
        self.historico_doenca = historico_doenca
        self.criado_em = criado_em