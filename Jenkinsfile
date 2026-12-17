pipeline {
    agent any
    triggers { githubPush() }
    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/MosesHakiziyaremye/freshmart.git'
            }
        }
        stage('Install') {
            steps {
                bat 'cd backend && py -m pip install -r requirements.txt pytest bandit'
            }
        }
        stage('Test') {
            steps {
                bat 'cd backend && py -m pytest tests/ --junitxml=test-results.xml'
            }
            post {
                always { junit 'backend/test-results.xml' }
            }
        }
        stage('SAST') {
            steps {
                bat 'cd backend && py -m bandit -r app/ -f json -o bandit-report.json'
            }
            post {
                always { archiveArtifacts artifacts: 'backend/bandit-report.json', allowEmptyArchive: true }
            }
        }
        stage('Build Images') {
            steps {
                bat 'docker build -t freshmart-backend:1.0.0 ./backend'
                bat 'docker build -t freshmart-frontend:1.0.0 ./frontend'
            }
        }
        stage('Deploy to Minikube') {
            when { branch 'main' }
            steps {
                bat 'helm upgrade --install freshmart ./helm/freshmart -n freshmart'
                bat 'kubectl delete pod -l app=freshmart-backend -n freshmart'
                bat 'kubectl delete pod -l app=freshmart-frontend -n freshmart'
            }
        }
    }
}