from fastapi import FastAPI
app=FastAPI(title='Deployment Demo')
@app.get('/health')
def health(): return {'status':'ok'}
@app.get('/')
def index(): return {'service':'portfolio-demo'}
