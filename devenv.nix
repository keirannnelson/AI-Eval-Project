{ pkgs, ... }: {
  dotenv.enable = true;
  languages = {
    # devenv.sh/languages/python/
    python = {
      enable = true;
      version = "3.12";
      venv.enable = true;
    };
  };
}