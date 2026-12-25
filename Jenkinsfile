// Équivalent simple Jenkinsfile (alternative citée dans le PDF à GitHub Actions / GitLab CI)
pipeline {
    agent any

    stages {
        stage('Lint & Tests') {
            steps {
                sh 'pip install --no-cache-dir -r app/requirements.txt -r app/requirements-dev.txt'
                sh 'flake8 --max-line-length=100 app tests'
                sh 'pytest -v'
            }
        }

        stage('Secrets & SAST') {
            steps {
                sh 'pip install --no-cache-dir bandit==1.9.4'
                sh 'bandit -r app -ll'
            }
        }

        stage('Build Docker & Trivy') {
            steps {
                sh 'docker build -t devsecops-demo-app:latest .'
                sh 'trivy image --severity CRITICAL,HIGH --exit-code 1 devsecops-demo-app:latest'
            }
        }
    }

    post {
        failure {
            echo 'Pipeline bloqué : vérifier les rapports de sécurité !'
        }
        success {
            echo 'Pipeline réussi : artefact conforme à la politique DevSecOps.'
        }
    }
}
