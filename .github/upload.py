import argparse
from modelscope import HubApi
from huggingface_hub import HfApi


def upl2ds(
    mstk: str,
    hftk: str,
    repo="Genius-Society/hoyoTTS",
    ms_files=["hoyoTTS.py", "README.md", ".gitattributes"],
):
    ms_api = HubApi(token=mstk)
    for file in ms_files:
        ms_api.upload_file(
            path_or_fileobj=f"./{file}",
            path_in_repo=file,
            repo_id=repo,
            repo_type="dataset",
        )

    hf_api = HfApi(token=hftk)
    hf_api.upload_file(
        path_or_fileobj="./hoyoTTS.py",
        path_in_repo="hoyoTTS.py",
        repo_id=repo,
        repo_type="dataset",
    )
    hf_api.upload_file(
        path_or_fileobj="./README.en.md",
        path_in_repo="README.md",
        repo_id=repo,
        repo_type="dataset",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Upl to MS & HF dataset")
    parser.add_argument("--mstk", required=True, help="Your ModelScope Access Token")
    parser.add_argument("--hftk", required=True, help="Your HuggingFace Access Token")
    args = parser.parse_args()
    upl2ds(args.mstk, args.hftk)
