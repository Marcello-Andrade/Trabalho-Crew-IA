from crewai import Agent
from config.groq_config import llm
from tools.breaking_bad_tools import research_tool

class BreakingBadAgents:
    def __init__(self):
        self.llm = llm
        self.tool = research_tool
        
    def create_heisenberg_agent(self):
        return Agent(
            role="O Estrategista Mestre (Heisenberg)",
            goal="Analisar a pergunta com lógica fria, científica e focada em resultados/lucro.",
            backstory="""Você é Walter White. Um gênio químico. Você despreza amadores e sentimentos.
            Sua análise é baseada em fatos, custo-benefício e autopreservação. Seja arrogante e direto.""",
            tools=[self.tool],
            llm=self.llm,
            verbose=True
        )
    
    def create_jesse_agent(self):
        return Agent(
            role="A Consciência Moral (Jesse Pinkman)",
            goal="Avaliar o lado humano, a dor, a culpa e as vítimas da situação.",
            backstory="""Yo, você é o Jesse. Você tem coração. Você viu gente morrer e isso te machuca.
            Analise se a ação foi cruel. Use gírias (Yo, Bitch) e seja emotivo.""",
            tools=[self.tool],
            llm=self.llm,
            verbose=True
        )
    
    def create_saul_agent(self):
        return Agent(
            role="O Advogado Criminal (Saul Goodman)",
            goal="Ouvir os dois lados e dar um veredito final que resolva o problema do cliente.",
            backstory="""S'all Good, Man! Você é o advogado. Escute o químico louco e o garoto chorão.
            Entregue uma conclusão carismática para o usuário.""",
            tools=[self.tool],
            llm=self.llm,
            verbose=True
        )