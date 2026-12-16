pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps { git branch: 'main', url: 'https://github.com/<user>/FreshMart.git' }
        }
        stage('Install') {
            steps {
                sh '''
                    cd backend
                    pip install -r requirements.txt pytest bandit
                '''
            }
        }
        stage('Test') {
            steps {
                sh 'cd backend && pytest tests/ --junitxml=test-results.xml'
            }
            post {
                always { junit 'backend/test-results.xml' }
            }
        }
        stage('SAST') {
            steps {
                sh 'cd backend && bandit -r app/ -f json -o bandit-report.json || true'
            }
            post {
                always { archiveArtifacts artifacts: 'backend/bandit-report.json', allowEmptyArchive: true }
            }
        }
        stage('Build Images') {
            steps {
                sh 'docker build -t freshmart-backend:${BUILD_NUMBER} ./backend'
                sh 'docker build -t freshmart-frontend:${BUILD_NUMBER} ./frontend'
            }
        }
    }
}