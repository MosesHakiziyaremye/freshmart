pipeline {
    agent any

    triggers {
        githubPush()
    }

    environment {
        BACKEND_IMAGE  = "freshmart-backend:1.0.0"
        FRONTEND_IMAGE = "freshmart-frontend:1.0.0"
        NAMESPACE      = "freshmart"
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/MosesHakiziyaremye/freshmart.git'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '''
                    cd backend
                    py -m pip install -r requirements.txt
                    py -m pip install pytest bandit
                '''
            }
        }

        stage('Unit & Integration Tests') {
            steps {
                bat 'cd backend && py -m pytest tests/ --junitxml=test-results.xml'
            }
            post {
                always {
                    junit 'backend/test-results.xml'
                }
            }
        }

        stage('SAST - Bandit') {
            steps {
                bat 'cd backend && py -m bandit -r app/ -f json -o bandit-report.json'
            }
            post {
                always {
                    archiveArtifacts artifacts: 'backend/bandit-report.json', allowEmptyArchive: true
                }
            }
        }

        stage('Build Images in Minikube') {
            steps {
                bat '''
                    set PATH=C:\\minikube;C:\\Program Files\\Docker\\Docker\\resources\\bin;%PATH%
                    minikube image build -t freshmart-backend:1.0.0 ./backend
                    minikube image build -t freshmart-frontend:1.0.0 ./frontend
                '''
            }
        }

        stage('Database Migration') {
            when { branch 'main' }
            steps {
                bat '''
                    set PATH=C:\\minikube;%PATH%
                    for /f "tokens=*" %%i in ('kubectl get pod -l app=freshmart-db -n freshmart -o jsonpath="{.items[0].metadata.name}"') do set DBPOD=%%i
                    kubectl exec %DBPOD% -n freshmart -- psql -U freshmart_user -d freshmart -c "ALTER TABLE products ADD COLUMN IF NOT EXISTS branch VARCHAR(50) DEFAULT 'Nyarugenge';"
                    kubectl exec %DBPOD% -n freshmart -- psql -U freshmart_user -d freshmart -c "ALTER TABLE products ADD COLUMN IF NOT EXISTS created_at TIMESTAMP DEFAULT NOW();"
                '''
            }
        }

        stage('Deploy with Helm to Minikube') {
            when { branch 'main' }
            steps {
                bat '''
                    set PATH=C:\\minikube;C:\\Users\\user\\bin;%PATH%
                    helm upgrade --install freshmart ./helm/freshmart -n freshmart --create-namespace
                    kubectl delete pod -l app=freshmart-backend -n freshmart --ignore-not-found=true
                    kubectl delete pod -l app=freshmart-frontend -n freshmart --ignore-not-found=true
                    kubectl rollout status deployment/freshmart-backend -n freshmart --timeout=120s
                    kubectl rollout status deployment/freshmart-frontend -n freshmart --timeout=120s
                '''
            }
        }
    }

    post {
        success {
            echo 'FreshMart pipeline succeeded: build, test, SAST, images, migration and Helm deploy complete.'
        }
        failure {
            echo 'FreshMart pipeline failed. Check Console Output.'
        }
    }
}
