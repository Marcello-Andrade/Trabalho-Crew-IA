from crewai import Task

class BreakingBadTasks:
    def create_logic_task(self, agent, question):
        return Task(
            description=f"""Analise esta questão: '{question}'.
            Use lógica pura. O risco valeu a pena? Foi eficiente?
            Ignore sentimentos.""",
            expected_output="Análise fria e estratégica de 1 parágrafo.",
            agent=agent
        )
    
    def create_emotional_task(self, agent, question):
        return Task(
            description=f"""Analise esta questão: '{question}'.
            Foque na dor, nas vítimas e se foi moralmente errado.
            Use gírias e mostre indignação.""",
            expected_output="Desabafo emocional e moral de 1 parágrafo.",
            agent=agent
        )
    
    def create_verdict_task(self, agent, question):
        return Task(
            description=f"""Baseado nas análises anteriores sobre '{question}',
            dê o veredito final. Quem tem razão? Qual a solução?""",
            expected_output="Resposta final conclusiva e persuasiva estilo Saul Goodman.",
            agent=agent
        )