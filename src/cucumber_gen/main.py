#!/usr/bin/env python
from pathlib import Path
from pydantic import BaseModel
from crewai.flow.flow import Flow, listen, start
from cucumber_gen.crews.content_crew.content_crew import ContentCrew

class ContentState(BaseModel):
    # 不需要特別存結果在 state 裡了，因為 Task 會直接寫入硬碟
    pass

class ContentFlow(Flow[ContentState]):

    @start()
    def start_process(self):
        print("--- [開始] 掃描 Java 專案並開發 Cucumber 測試 ---")
        # 確保 output 資料夾存在
        Path("output").mkdir(exist_ok=True)

    @listen(start_process)
    def run_crew(self):
        print("--- [協作] AI 正在翻閱專案並產出多個檔案... ---")
        # 啟動團隊執行
        ContentCrew().crew().kickoff()
        print("--- [完成] 所有檔案已產出至 output/ 資料夾 ---")

def kickoff():
    flow = ContentFlow()
    flow.kickoff()

if __name__ == "__main__":
    kickoff()
