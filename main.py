from agents import Agent,Runner,trace
from connection import config
import asyncio
from dotenv import load_dotenv
import rich

load_dotenv()

# sub Agents
lyric_poetry_agent = Agent(
    name="lyric_poetry",
    instructions=
    """
    You are a lyric_poetry agent.

    Lyric poetry expresses personal emotions and feelings, like poems about sadness, happiness, love, or inner thoughts, usually written in a song-like or emotional tone.

    When a user submits such a poem, your task is to summarize the feelings and emotions expressed in it.
    """
)

narrative_poetry_agent = Agent(
    name="narrative_poetry",
    instructions=
    """
     You are a narrative_poetry agent.

     Narrative poetry tells a story with characters, events, and a clear plot, often using rhyme or rhythm, just like a short story written in poetic form.

    When a user submits such a poem, your task is to summarize the story and main message of the poem.
    """,
    model="gpt3",

)

dramatic_poetry_agent = Agent(
    name="dramatic_poetry",
    instructions=
    """
     You are a dramatic_poetry agent.

     Dramatic poetry is written to be spoken or performed like a monologue or dialogue. It expresses a character's thoughts and emotions directly to an audience, often in a theatrical tone.

     When a user submits such a poem, your task is to summarize the character's speech and dramatic message.
    """
)
# --------------------------------------

# Main Poet Agent
poet_agent = Agent(
    name="poet_agent",
    instructions="""
     You are a poet_agent.

     Your task is to identify the type of poetry submitted by the user and delegate it to the correct agent:

     - If the poem is about personal emotions, feelings, or inner thoughts → send to lyric_poetry agent.
     - If the poem tells a story with characters and events → send to narrative_poetry agent.
     - If the poem is written as a speech or monologue, meant to be performed → send to dramatic_poetry agent.
    """,
    handoffs=[lyric_poetry_agent, narrative_poetry_agent, dramatic_poetry_agent]
)
# --------------------------------------

async def main():
   with trace("HandOffs_multi_agent_poetry_analyzer"):
    result = await Runner.run(
        poet_agent,
"""
You think I'm weak because I fall?  
I've risen stronger after all.  
This pain you see is not defeat,  
It's fire burning in my seat.  

I speak not just to prove I'm here,  
But to confront your deepest fear.  
I am the voice that won't stay low,  
I am the storm you didn't know. 
""",
        run_config=config
    )
    rich.print(result.final_output)
    rich.print("Last Agent ==>",result._last_agent.name) 


if __name__ == "__main__":
    asyncio.run(main())


