
1) Install python and dependencies
```bash
sudo apt update && sudo apt install python3 python3-pip -y
cd /home/user/tp
pip3 install requests==2.31.0
```

2) Edit `tp_agent.py` and replace `<SERVER_IP_HERE>` with correct IP

3) Run the agent
```bash
python3 tp_agent.py
