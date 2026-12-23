# Technical Notes

## Biggest Docker problem and solution
A common issue when containerizing a web application is that the development server binds only to `127.0.0.1`. Inside a container, this prevents access from the host machine. TaskTrack explicitly binds Flask to `0.0.0.0` and exposes port `5000`; Docker Compose maps that port to the host. The image also installs dependencies from the pinned `requirements.txt` file so builds are repeatable.

## Most important Git/GitHub lesson
Small, focused commits make the project history understandable and easier to review. Commit each meaningful stage separately, use descriptive messages such as `feat: add task management API` and `docker: add container build`, and verify the remote repository after pushing.
