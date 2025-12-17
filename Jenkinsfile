pipeline {
    agent any
    
    environment {
        PYTHON_VERSION = '3.11'
        VENV_DIR = 'venv'
        BROWSER = 'chrome'
    }
    
    parameters {
        choice(
            name: 'BROWSER',
            choices: ['chrome', 'firefox', 'edge'],
            description: 'Select browser for test execution'
        )
        choice(
            name: 'TAGS',
            choices: ['all', 'smoke', 'critical', 'regression'],
            description: 'Select test tags to run'
        )
    }
    
    stages {
        stage('Checkout') {
            steps {
                checkout scm
                echo 'Code checked out successfully'
            }
        }
        
        stage('Setup Python Environment') {
            steps {
                sh '''
                    python3 -m venv ${VENV_DIR}
                    . ${VENV_DIR}/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
                echo 'Python environment setup complete'
            }
        }
        
        stage('Create Directories') {
            steps {
                sh '''
                    mkdir -p logs
                    mkdir -p screenshots
                    mkdir -p reports
                    mkdir -p allure-results
                '''
                echo 'Required directories created'
            }
        }
        
        stage('Run Behave Tests') {
            steps {
                script {
                    def tagOption = params.TAGS == 'all' ? '' : "--tags=${params.TAGS}"
                    
                    sh """
                        . ${VENV_DIR}/bin/activate
                        export BROWSER=${params.BROWSER}
                        behave -f allure_behave.formatter:AllureFormatter -o allure-results --junit --junit-directory reports ${tagOption} features/ || true
                    """
                }
                echo "Tests executed with browser: ${params.BROWSER}"
            }
        }
        
        stage('Generate Allure Report') {
            steps {
                script {
                    allure([
                        includeProperties: false,
                        jdk: '',
                        properties: [],
                        reportBuildPolicy: 'ALWAYS',
                        results: [[path: 'allure-results']]
                    ])
                }
                echo 'Allure report generated'
            }
        }
        
        stage('Publish JUnit Reports') {
            steps {
                junit 'reports/*.xml'
                echo 'JUnit reports published'
            }
        }
        
        stage('Archive Artifacts') {
            steps {
                archiveArtifacts artifacts: 'allure-results/**/*', allowEmptyArchive: true
                archiveArtifacts artifacts: 'reports/**/*', allowEmptyArchive: true
                archiveArtifacts artifacts: 'screenshots/**/*', allowEmptyArchive: true
                archiveArtifacts artifacts: 'logs/**/*', allowEmptyArchive: true
                echo 'Artifacts archived'
            }
        }
    }
    
    post {
        always {
            echo 'Pipeline execution completed'
            // Clean workspace
            cleanWs()
        }
        success {
            echo "✅ Behave BDD tests passed successfully with ${params.BROWSER}!"
            echo '📊 View Allure report in Jenkins UI'
        }
        failure {
            echo "❌ Behave BDD tests failed with ${params.BROWSER}"
            echo '🔍 Check Allure report and screenshots for details'
        }
    }
}