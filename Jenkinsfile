pipeline {
    agent any

    environment {
        IMAGE_NAME = "mnist-retrain-demo"
        DOCKER_REGISTRY = "docker.io/anas974"           // Replace with your Docker registry URL
        KUBE_CONFIG_CREDENTIALS_ID = "kubeconfig-cred-id"  // Jenkins credential ID for kubeconfig file
        DOCKER_CREDENTIALS_ID = "docker-hub-token"             // Jenkins credential ID for Docker registry credentials
    }

    stages {
        stage('Build Docker Image') {
            steps {
                script {
                    sh "docker build -t ${IMAGE_NAME}:latest ."
                }
            }
        }

        stage('Run Training') {
            steps {
                script {
                    // Run training inside built Docker image to generate model and metrics
                    sh "docker run --rm ${IMAGE_NAME}:latest python train.py"
                }
            }
        }

        stage('Rebuild Docker Image with Model') {
            steps {
                script {
                    // Rebuild to include generated model and metrics in image
                    sh "docker build -t ${IMAGE_NAME}:latest ."
                }
            }
        }

        stage('Push Docker Image') {
            when {
                expression { env.DOCKER_REGISTRY != "" }
            }
            steps {
                script {
                    withCredentials([usernamePassword(credentialsId: DOCKER_CREDENTIALS_ID, usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_PASS')]) {
                        sh """
                            docker login -u $DOCKER_USER -p $DOCKER_PASS ${DOCKER_REGISTRY}
                            docker tag ${IMAGE_NAME}:latest ${DOCKER_REGISTRY}/${IMAGE_NAME}:latest
                            docker push ${DOCKER_REGISTRY}/${IMAGE_NAME}:latest
                        """
                    }
                }
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                script {
                    withCredentials([file(credentialsId: KUBE_CONFIG_CREDENTIALS_ID, variable: 'KUBECONFIG_FILE')]) {
                        sh 'export KUBECONFIG=$KUBECONFIG_FILE && kubectl apply -f k8s/deployment.yml && kubectl apply -f k8s/service.yml'
                    }
                }
            }
        }
    }

    post {
        success {
            echo 'Build, training, and deployment succeeded.'
            // Add notification steps here if needed
        }
        failure {
            echo 'Build or deployment failed.'
            // Add failure notifications here
        }
    }
}
