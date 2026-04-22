import os

# --- 強制開啟安全路徑存取，必須在 import crewai 相關工具前設定 ---
os.environ["CREW_TOOLS_ALLOW_UNSAFE_PATHS"] = "true"
os.environ["CREWAI_TOOLS_ALLOW_UNSAFE_PATHS"] = "true"

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import DirectoryReadTool, FileReadTool

@CrewBase
class ContentCrew():
    """Cucumber 測試自動開發團隊 - 完整專案掃描版"""

    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    # 設定專案根目錄工具 (自動處理使用者路徑)
    project_path = os.path.expanduser("~/Desktop/antigravity_workspace/online-banking/")
    
    # 初始化工具
    docs_tool = DirectoryReadTool(directory=project_path)
    file_tool = FileReadTool()

    @agent
    def requirement_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['requirement_analyst'],
            verbose=True,
            llm=os.getenv("MODEL"),
            # 賦予分析師翻閱目錄與讀取檔案的能力
            tools=[self.docs_tool, self.file_tool]
        )

    @agent
    def java_developer(self) -> Agent:
        return Agent(
            config=self.agents_config['java_developer'],
            verbose=True,
            llm=os.getenv("MODEL")
        )

    @agent
    def qa_reviewer(self) -> Agent:
        return Agent(
            config=self.agents_config['qa_reviewer'],
            verbose=True,
            llm=os.getenv("MODEL")
        )

    @task
    def analysis_task(self) -> Task:
        return Task(config=self.tasks_config['analysis_task'])

    @task
    def coding_task(self) -> Task:
        return Task(config=self.tasks_config['coding_task'])

    @task
    def review_task(self) -> Task:
        return Task(config=self.tasks_config['review_task'])

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )
