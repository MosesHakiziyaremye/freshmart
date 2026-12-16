pipeline {
    agent any

    environment {
        // Docker image naming
        FRONTEND_IMAGE = "your-dockerhub-user/freshmart-frontend"
        BACKEND_IMAGE  = "your-dockerhub-user/freshmart-backend"
        TAG            = "${BUILD_NUMBER}"
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/<你的用户名>/FreshMart.git'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    cd backend
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install -r requirements.txt
                    pip install pytest bandit
                '''
            }
        }

        stage('Unit & Integration Tests') {
            steps {
                sh '''
                    cd backend
                    . venv/bin/activate
                    pytest tests/ --junitxml=test-results.xml
                '''
            }
            post {
                always {
                    junit 'backend/test-results.xml'
                }
            }
        }

        stage('SAST - Bandit') {
            steps {
                sh '''
                    cd backend
                    . venv/bin/activate
                    bandit -r app/ -f json -o bandit-report.json || true
                '''
            }
            post {
                always {
                    archiveArtifacts artifacts: 'backend/bandit-report.json', allowEmptyArchive: true
                }
            }
        }

        stage('Build Docker Images') {
            steps {
                sh '''
                    docker build -t ${FRONTEND_IMAGE}:${TAG} ./frontend
                    docker build -t ${BACKEND_IMAGE}:${TAG} ./backend
                '''
            }
        }

        stage('Deploy to Target Server') {
            when {
                branch 'main'
            }
            steps {
                sshagent(['app-server-ssh']) {
                    sh '''
                        ssh -o StrictHostKeyChecking=no ubuntu@<目标服务器IP> "
                            cd ~/FreshMart || git clone https://github.com/<你的用户名>/FreshMart.git ~/FreshMart
                            cd ~/FreshMart
                            git pull origin main
                            docker-compose down
                            docker-compose up -d --build
                        "
                    '''
                }
            }
        }
    }
}