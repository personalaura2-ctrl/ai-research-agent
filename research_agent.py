
from crewai import Agent, Task, Crew, Process, LLM

from tools import DuckDuckGoSearchTool


def generate_research_report(topic, groq_api_key):

    # 1. Connect to Groq
    llm = LLM(
        model="groq/openai/gpt-oss-120b",
        api_key=groq_api_key,
        temperature=0.2,
        max_tokens=6000,
        timeout=180
    )

    # 2. Initialize DuckDuckGo tool
    search_tool = DuckDuckGoSearchTool()

    # 3. Create our single AI agent
    researcher = Agent(

        role="Professional AI Research Analyst",

        goal=(
            "Research the given topic using online sources "
            "and produce an accurate, informative report."
        ),

        backstory=(
            "You are an experienced research analyst. "
            "You specialize in online research, information "
            "analysis, identifying important findings, and "
            "writing professional research reports."
        ),

        llm=llm,

        tools=[search_tool],

        verbose=True,

        allow_delegation=False,

        max_iter=10
    )

    # 4. Create the research task
    research_task = Task(

        description=f"""
        Conduct detailed research on this topic:

        {topic}

        Follow these instructions:

        1. Understand the research topic.
        2. Identify its important subtopics.
        3. Search the internet using DuckDuckGo.
        4. Gather information from relevant sources.
        5. Compare and analyze the information.
        6. Identify important findings.
        7. Explain challenges and limitations.
        8. Discuss future developments.

        Write the final report using this structure:

        # Research Report: {topic}

        ## 1. Executive Summary

        Summarize the entire research.

        ## 2. Introduction

        Introduce the topic and explain its importance.

        ## 3. Background

        Explain the background and context.

        ## 4. Detailed Research and Analysis

        Discuss the major aspects of the topic.

        ## 5. Key Findings

        Present the important findings.

        ## 6. Challenges and Limitations

        Discuss relevant challenges and limitations.

        ## 7. Future Perspectives

        Explain possible future developments.

        ## 8. Conclusion

        Summarize the research.

        ## 9. References

        Include the actual source URLs.

        IMPORTANT RULES:

        - Never invent statistics or facts.
        - Never invent source URLs.
        - Use multiple sources where possible.
        - Distinguish facts from your own analysis.
        - Mention when information is uncertain.
        - Do not claim to have read full articles
          when you only received search snippets.
        - Write in clear professional English.
        - Avoid unnecessary repetition.
        """,

        expected_output=(
            "A comprehensive Markdown research report "
            "containing all nine sections, with relevant "
            "source URLs and evidence-based analysis."
        ),

        agent=researcher
    )

    # 5. Create a single-agent crew
    research_crew = Crew(

        agents=[researcher],

        tasks=[research_task],

        process=Process.sequential,

        verbose=True
    )

    # 6. Start the research
    result = research_crew.kickoff()

    return result.raw
