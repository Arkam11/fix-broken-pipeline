import subprocess
import pytest

def run_command(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result

def test_requirements_flask_version():
    """Test that flask version is compatible (>=2.3.0)"""
    result = run_command("pip show flask")
    assert result.returncode == 0, "Flask is not installed"
    output = result.stdout
    for line in output.split('\n'):
        if line.startswith('Version:'):
            version = line.split(':')[1].strip()
            parts = version.split('.')
            major, minor = int(parts[0]), int(parts[1])
            assert major >= 2 and minor >= 3, \
                f"Flask version {version} is too old, needs >= 2.3.0"

def test_requirements_werkzeug_version():
    """Test that Werkzeug version is compatible with Flask"""
    result = run_command("pip show werkzeug")
    assert result.returncode == 0, "Werkzeug is not installed"
    output = result.stdout
    for line in output.split('\n'):
        if line.startswith('Version:'):
            version = line.split(':')[1].strip()
            parts = version.split('.')
            major, minor = int(parts[0]), int(parts[1])
            assert major >= 2 and minor >= 3, \
                f"Werkzeug version {version} is incompatible with Flask 2.3.x"

def test_requirements_redis_version():
    """Test that redis version is 4.x or higher"""
    result = run_command("pip show redis")
    assert result.returncode == 0, "Redis is not installed"
    output = result.stdout
    for line in output.split('\n'):
        if line.startswith('Version:'):
            version = line.split(':')[1].strip()
            major = int(version.split('.')[0])
            assert major >= 4, \
                f"Redis version {version} is too old, needs >= 4.0.0"

def test_dockerfile_uses_python312():
    """Test that Dockerfile uses python 3.12"""
    result = run_command("cat /app/Dockerfile")
    assert result.returncode == 0, "Could not read Dockerfile"
    assert "python:3.12" in result.stdout, \
        "Dockerfile does not use python:3.12 base image"

def test_dockerfile_exposes_port_5000():
    """Test that Dockerfile exposes port 5000"""
    result = run_command("cat /app/Dockerfile")
    assert result.returncode == 0, "Could not read Dockerfile"
    assert "EXPOSE 5000" in result.stdout, \
        "Dockerfile does not expose port 5000"

def test_dockerfile_correct_cmd():
    """Test that Dockerfile CMD does not have incorrect --port argument"""
    result = run_command("cat /app/Dockerfile")
    assert result.returncode == 0, "Could not read Dockerfile"
    assert "--port" not in result.stdout, \
        "Dockerfile CMD still has incorrect --port argument"
    assert "app.py" in result.stdout, \
        "Dockerfile CMD is incorrect"

def test_app_port_env_variable():
    """Test that APP_PORT environment variable is set to 5000"""
    result = run_command("cat /app/Dockerfile")
    assert result.returncode == 0, "Could not read Dockerfile"
    assert "APP_PORT=5000" in result.stdout, \
        "APP_PORT environment variable is not set to 5000"

def test_requirements_file_exists():
    """Test that requirements.txt exists and is not empty"""
    result = run_command("cat /app/requirements.txt")
    assert result.returncode == 0, "requirements.txt does not exist"
    assert len(result.stdout.strip()) > 0, "requirements.txt is empty"

def test_requirements_file_has_compatible_versions():
    """Test that requirements.txt has compatible package versions"""
    result = run_command("cat /app/requirements.txt")
    assert result.returncode == 0, "requirements.txt does not exist"
    content = result.stdout
    assert "flask" in content.lower(), "requirements.txt missing flask"
    assert "werkzeug" in content.lower(), "requirements.txt missing werkzeug"
    assert "redis" in content.lower(), "requirements.txt missing redis"

def test_no_version_conflicts():
    """Test that there are no pip dependency conflicts"""
    result = run_command("pip check")
    assert result.returncode == 0, \
        f"Pip dependency conflicts found: {result.stdout}"
