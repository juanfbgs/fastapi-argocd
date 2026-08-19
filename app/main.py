import os

from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

app = FastAPI()

# Set up Jinja2 templates folder
templates = Jinja2Templates(directory="app/templates")


@app.get("/")
def render_dashboard(request: Request):
    cluster_info = {
        "cluster_name": os.getenv("CLUSTER_NAME", "minikube-local"),
        "namespace": os.getenv("POD_NAMESPACE", "default"),
        "hostname": os.getenv("HOSTNAME", "localhost"),
    }

    argo_apps = [
        {
            "name": "fastapi-dashboard",
            "health": "Healthy",
            "sync": "Synced",
            "repo": "https://github.com/juanfbgs/fastapi-argocd",
        },
        {
            "name": "guestbook",
            "health": "Healthy",
            "sync": "Synced",
            "repo": "https://github.com/argoproj/argo-cd-example-apps",
        },
    ]

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "request": request,
            "cluster_name": cluster_info["cluster_name"],
            "namespace": cluster_info["namespace"],
            "hostname": cluster_info["hostname"],
            "apps": argo_apps,
        },
    )
