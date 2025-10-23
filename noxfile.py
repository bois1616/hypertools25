import nox

PYTHONS = ["3.13"]

# @nox.session(python=PYTHONS)
# def tests(session):
#     """Tests ausführen. Zusätzliche pytest-Argumente mitgeben: nox -s tests -- -k foo"""
#     session.install("pytest")
#     # Editable install, damit Importe aus src/ funktionieren (pyproject/setup.cfg vorausgesetzt)
#     session.install("-e", ".")
#     session.run("pytest", *session.posargs)

@nox.session
def lint(session):
    """Ruff prüfen"""
    session.install("ruff")
    session.run("ruff", "check", "src")

@nox.session(python=PYTHONS)
def typecheck(session):
    """mypy typecheck"""
    session.install("mypy")
    session.run("mypy", "src")

@nox.session
def format(session):
    """Code formatieren (ruff)"""
    session.install("ruff")
    session.run("ruff", "format", "src")
