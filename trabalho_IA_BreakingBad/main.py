import os
from crewai import Crew, Process
from agents import BreakingBadAgents
from tasks import BreakingBadTasks
from dotenv import load_dotenv

# Carrega o ambiente
load_dotenv()

def main():
    print("### TRIBUNAL BREAKING BAD INICIADO ###")
    
    # 1. Pergunta do Usuário
    pergunta = input("Qual a situação a ser julgada? (Ex: O Walt devia ter salvado a Jane?): ")
    if not pergunta:
        pergunta = "O Walter White estava certo em criar metanfetamina?"

    # 2. Instanciar Classes
    agents_obj = BreakingBadAgents()
    tasks_obj = BreakingBadTasks()

    # 3. Criar Agentes
    heisenberg = agents_obj.create_heisenberg_agent()
    jesse = agents_obj.create_jesse_agent()
    saul = agents_obj.create_saul_agent()

    # 4. Criar Tarefas (Passando a pergunta)
    task1 = tasks_obj.create_logic_task(heisenberg, pergunta)
    task2 = tasks_obj.create_emotional_task(jesse, pergunta)
    task3 = tasks_obj.create_verdict_task(saul, pergunta)

    # 5. Criar Crew
    bb_crew = Crew(
        agents=[heisenberg, jesse, saul],
        tasks=[task1, task2, task3],
        process=Process.sequential,
        verbose=True
    )

    # 6. Executar
    resultado = bb_crew.kickoff()
    
    print("\n\n########################")
    print("## VEREDITO FINAL ##")
    print("########################\n")
    print(resultado)

if __name__ == "__main__":
    main()