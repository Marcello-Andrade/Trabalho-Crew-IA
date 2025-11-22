from crewai.tools import BaseTool

class BreakingBadResearchTool(BaseTool):
    name: str = "Enciclopédia de Albuquerque"
    description: str = "Fornece fatos essenciais e perfis de personagens sobre Breaking Bad."
    
    def _run(self, query: str) -> str:
        knowledge_base = {
            "história": "Walter White, professor com câncer, vira o traficante Heisenberg para deixar dinheiro para a família, mas é corrompido pelo ego.",
            "personagens": "Walter White (Lógica/Ego), Jesse Pinkman (Emoção/Culpa), Saul Goodman (Advogado/Mediador), Gus Fring (Negócios), Skyler (Família).",
            "moralidade": "A série discute se os fins justificam os meios e as consequências de ações imorais.",
            "química": "A metanfetamina azul (99.1% pura) é a assinatura de Walt."
        }
        
        query_lower = query.lower()
        for key, value in knowledge_base.items():
            if key in query_lower:
                return f"**{key.upper()}**: {value}"
        
        return "Breaking Bad é uma série sobre transformação moral, orgulho e consequências."

research_tool = BreakingBadResearchTool()