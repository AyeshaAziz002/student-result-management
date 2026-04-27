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
                sh 'sudo docker build -t student-result-app .'
            }
        }

        stage('Run Docker Container') {
            steps {
                sh '''
                sudo docker stop student-app || true
                sudo docker rm student-app || true
                sudo docker run -d -p 5000:5000 --name student-app student-result-app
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
