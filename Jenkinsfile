pipeline {
    agent any

    stages {
        stage('Git Checkout') {
            steps {
                echo 'Fetching project from GitHub...'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t student-result-app .'
            }
        }

        stage('Run Docker Container') {
            steps {
                sh '''
                docker stop student-app || true
                docker rm student-app || true
                docker run -d -p 5000:5000 --name student-app student-result-app
                '''
            }
        }

        stage('Deployment Success') {
            steps {
                echo 'Application deployed successfully!'
            }
        }
    }
}
