
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'ESP32 Camera Automation Project'
                echo 'Source code checkout completed'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install pytest pytest-html pytest-cov
                '''
            }
        }

        stage('Run Automated Tests') {
            steps {
                sh '''
                    . venv/bin/activate
                    pytest -v \
                    --junitxml=reports/results.xml \
                    --html=reports/camera_test_report.html \
                    --self-contained-html
                '''
            }
        }
    }

    post {
        always {
            junit 'reports/results.xml'

            archiveArtifacts artifacts: 'reports/*',
                             allowEmptyArchive: true
        }

        success {
            echo 'All ESP32 camera simulation tests passed!'
        }

        failure {
            echo 'Some automation tests failed!'
        }
    }
}
