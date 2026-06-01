from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool


@CrewBase
class MonEcosysteme:
    """Ecosysteme de veille Telmatik - Tootelo Innovation"""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    search_tool = SerperDevTool()

    @agent
    def agent_veille_concurrents_qc(self) -> Agent:
        return Agent(
            config=self.agents_config["agent_veille_concurrents_qc"],
            tools=[self.search_tool],
            verbose=True
        )

    @agent
    def agent_veille_reglementaire_qc(self) -> Agent:
        return Agent(
            config=self.agents_config["agent_veille_reglementaire_qc"],
            tools=[self.search_tool],
            verbose=True
        )

    @agent
    def agent_veille_techno(self) -> Agent:
        return Agent(
            config=self.agents_config["agent_veille_techno"],
            tools=[self.search_tool],
            verbose=True
        )

    @agent
    def agent_veille_main_oeuvre(self) -> Agent:
        return Agent(
            config=self.agents_config["agent_veille_main_oeuvre"],
            tools=[self.search_tool],
            verbose=True
        )

    @agent
    def agent_analyste_stratege(self) -> Agent:
        return Agent(
            config=self.agents_config["agent_analyste_stratege"],
            verbose=True
        )

    @agent
    def agent_redacteur(self) -> Agent:
        return Agent(
            config=self.agents_config["agent_redacteur"],
            verbose=True
        )

    @task
    def tache_veille_concurrents(self) -> Task:
        return Task(
            config=self.tasks_config["tache_veille_concurrents"]
        )

    @task
    def tache_veille_reglementaire(self) -> Task:
        return Task(
            config=self.tasks_config["tache_veille_reglementaire"]
        )

    @task
    def tache_veille_technologique(self) -> Task:
        return Task(
            config=self.tasks_config["tache_veille_technologique"]
        )

    @task
    def tache_veille_main_oeuvre(self) -> Task:
        return Task(
            config=self.tasks_config["tache_veille_main_oeuvre"]
        )

    @task
    def tache_analyse_strategique(self) -> Task:
        return Task(
            config=self.tasks_config["tache_analyse_strategique"]
        )

    @task
    def tache_redaction_rapport(self) -> Task:
        import os
        os.makedirs("rapports", exist_ok=True)
        return Task(
            config=self.tasks_config["tache_redaction_rapport"]
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )
