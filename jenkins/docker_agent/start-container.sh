docker run -d --name jenkins-agent-docker --restart unless-stopped \
  --network host \
  -v /var/run/docker.sock:/var/run/docker.sock \
  -v /var/jenkins_agent:/var/jenkins_agent \
  -e JENKINS_URL=http://localhost:8080/ \
  -e JENKINS_AGENT_NAME=docker-agent \
  -e JENKINS_SECRET="$JENKINS_SECRET" \
  -e JENKINS_WEB_SOCKET=true \
  -e JENKINS_AGENT_WORKDIR=/var/jenkins_agent \
  jenkins-agent-docker