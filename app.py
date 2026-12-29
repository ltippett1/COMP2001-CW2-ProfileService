import config

app = config.connex_app

app.add_api(config.basedir / "swagger.yml")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)