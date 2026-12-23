# Technical Notes

## Biggest Docker problem and solution
A common issue when containerizing a web application is that the development server binds only to `127.0.0.1`. Inside a container, this prevents access from the host machine. TaskTrack explicitly binds Flask to `0.0.0.0` and exposes port `5000`; Docker Compose maps that port to the host. The image also installs dependencies from the pinned `requirements.txt` file so builds are repeatable.

## Most important Git/GitHub lesson
Small, focused commits make the project history understandable and easier to review. Commit each meaningful stage separately, use descriptive messages such as `feat: add task management API` and `docker: add container build`, and verify the remote repository after pushing.

## Assignment 3 – Deployment Notes

### Deployment Platform
The project was deployed using Render as a Docker Web Service.

### Challenges and Solutions

1. **Docker Configuration:**  
   Configured the Dockerfile to build and run the TaskTrack application.

2. **GitHub Integration:**  
   Connected the GitHub repository to Render to deploy the project from the main branch.

3. **Deployment Configuration:**  
   Set the root directory to `TaskTrack-GitHub-Source`, selected the Docker environment, and configured port `5000`.

4. **Health Check:**  
   Configured the health check endpoint as `/health`. The endpoint returned a successful JSON response.

### Final Result
The application is accessible through the following public URL:

https://tasktrack-docker-github.onrender.com/

**Note:** Render is a managed Web Service platform, not a traditional VPS. SSH access and VPS installation steps were not performed.
