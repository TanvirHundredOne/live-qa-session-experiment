# live-qa-session-experiment
Experiment Live Q/A session with Multi-modal LLMs
#### video dataset, <a src="https://kaggle.com/datasets/df4922f1257431b22bb9ae40da5b7b7999af40d601dca0e6376af57718b66be2">kaggle link</a>
### commit nov 24, 2026
- Added exploration agents for each university courses' youtube playlists;  
- Check which video in each playlist has Q/A session/metada/video section;
- download the playlist if at least one video has such section; also create summary csv;
- set up environment and run the code
    - `pip install pip install yt-dlp`
    - `pip install ollama`
    - the structure of exploration agents, change the output directories manually in each of the agent script. i.e. `python mlss_okinawa_agent.py`, better way is to use `run.sh` to run agents with different arguments.
        ```
        exploration_agents
        ├── caltech_lfd_agent.py
        ├── cohere_labs_agent.py
        ├── cs50_agent.py
        ├── epfl_cs433_agent.py
        ├── fastai_agent.py
        ├── indaba_agent.py
        ├── khipu_agent.py
        ├── lxmls_agent.py
        ├── mit_qa_agent.py
        ├── mlss_okinawa_agent.py
        ├── qa_core.py
        ├── stanford_agent.py
        └── stanford_qa_agent.py
        ```
### commit nov 25, 2026
- added consolidated qa session information;


### commit dec 23 2026
- generated transcript using whisper.cpp, using kaggle notebook, and dataset.
