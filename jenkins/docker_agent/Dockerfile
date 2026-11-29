FROM jenkins/inbound-agent:latest-jdk21 AS agent

FROM alpine:3.20

RUN apk -U add openjdk21-jre-headless bash docker-cli git make

COPY --from=agent /usr/local/bin/jenkins-agent /usr/local/bin/jenkins-agent
COPY --from=agent /usr/share/jenkins/agent.jar /usr/share/jenkins/agent.jar

ENTRYPOINT ["/usr/local/bin/jenkins-agent"]