4.2 in docker terminal 

cd "DD"  
docker pull ubuntu:24.04 
docker run -it --name iris-server `
  -p 8000:8000 `
  -p 8501:8501 `
  --mount "type=bind,source=$($PWD.Path),target=/app" `
  ubuntu:24.04 bash
4. apt update  (it will take some time)
5. apt install -y python3 python3-pip python3-venv
6.python3 -m venv /opt/venv
7.source /opt/venv/bin/activate
8.pip install -r /app/requirements.txt
9.ls -l /app
10.cd /app
11. uvicorn main:app --host 0.0.0.0 --port 8000 > /tmp/fastapi.log 2>&1 & cat /tmp/fastapi.log

12.streamlit run iris_ui.py --server.address 0.0.0.0 --server.port 8501 --server.headless true

then in cmd of pc 
 -> Ipconfig


You will see some ipv4 address run it on your browser/ postman and at the end add :8000 or :8501 
 
ngrok website login and copy auth token  and type in cmd 



winget install ngrok -s msstore
2. ngrok config add-authtoken YOUR_AUTHTOKEN (here paste the auth token u just copied  )
3. ngrok http 8000  (for UI write 8501)



4.3 que 

winget install --id Cloudflare.cloudflared
.\cloudflared.exe tunnel --url http://localhost:8000

