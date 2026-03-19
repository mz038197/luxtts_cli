# LuxTTS CLI — Click 群組與 REPL
from __future__ import annotations

import sys

import click

from cli_anything.luxtts.core.encode import do_encode
from cli_anything.luxtts.core.generate import do_generate
from cli_anything.luxtts.core.model import do_info, do_load


@click.group(invoke_without_command=True)
@click.option("--json", "json_output", is_flag=True, help="機器可讀 JSON 輸出")
@click.pass_context
def cli(ctx, json_output):
    """LuxTTS CLI：語音克隆 TTS。無子指令時進入 REPL。"""
    ctx.ensure_object(dict)
    ctx.obj["json_output"] = json_output
    if ctx.invoked_subcommand is None:
        _repl(json_output)


def _repl(json_output: bool):
    """簡易 REPL：讀取整行，解析指令並轉發給對應子指令。"""
    click.echo("LuxTTS REPL（輸入 help / exit）")
    while True:
        try:
            line = input("luxtts> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not line:
            continue
        if line.lower() in ("exit", "quit", "q"):
            break
        if line.lower() == "help":
            click.echo("model load [--device cuda|cpu|mps] [--threads N]")
            click.echo("model info")
            click.echo("encode prompt AUDIO_PATH [--duration SEC] [--rms VAL]")
            click.echo("generate speech TEXT -o OUT [--prompt AUDIO] [--num-steps N] [--t-shift V] [--speed V] [--smooth]")
            click.echo("run TEXT REF_AUDIO OUTPUT [--device DEV] [--num-steps N] ...")
            continue
        argv = line.split()
        try:
            old_argv = sys.argv
            sys.argv = ["luxtts"] + argv
            try:
                cli(standalone_mode=False)
            finally:
                sys.argv = old_argv
        except SystemExit:
            pass
        except Exception as e:
            click.echo(str(e), err=True)


# ---- model ----
@cli.group("model")
@click.pass_context
def model_cmd(ctx):
    """模型載入與資訊。"""
    ctx.obj = ctx.parent.obj or {}


@model_cmd.command("load")
@click.option("--device", type=click.Choice(["cuda", "cpu", "mps"]), default="cuda")
@click.option("--threads", type=int, default=4)
@click.option("--model-path", type=str, default=None)
@click.pass_context
def model_load(ctx, device, threads, model_path):
    """載入 LuxTTS 模型。"""
    json_out = ctx.obj.get("json_output", False)
    click.echo(do_load(device=device, threads=threads, model_path=model_path, json_output=json_out))


@model_cmd.command("info")
@click.pass_context
def model_info(ctx):
    """顯示目前模型資訊。"""
    json_out = ctx.obj.get("json_output", False)
    click.echo(do_info(json_output=json_out))


# ---- encode ----
@cli.group("encode")
@click.pass_context
def encode_cmd(ctx):
    """編碼參考音檔。"""
    ctx.obj = ctx.parent.obj or {}


@encode_cmd.command("prompt")
@click.argument("audio_path", type=click.Path(exists=True))
@click.option("--duration", type=float, default=5.0)
@click.option("--rms", type=float, default=0.01)
@click.pass_context
def encode_prompt_cmd(ctx, audio_path, duration, rms):
    """從音檔編碼 prompt。"""
    json_out = ctx.obj.get("json_output", False)
    click.echo(do_encode(audio_path, duration=duration, rms=rms, json_output=json_out))


# ---- generate ----
@cli.group("generate")
@click.pass_context
def generate_cmd(ctx):
    """生成語音。"""
    ctx.obj = ctx.parent.obj or {}


@generate_cmd.command("speech")
@click.argument("text")
@click.option("-o", "--output", "output_path", required=True, type=click.Path())
@click.option("--prompt", "prompt_audio_path", type=click.Path(exists=True), default=None)
@click.option("--num-steps", type=int, default=4)
@click.option("--t-shift", type=float, default=0.9)
@click.option("--speed", type=float, default=1.0)
@click.option("--smooth", is_flag=True, help="return_smooth=True")
@click.option("--duration", type=float, default=5.0)
@click.option("--rms", type=float, default=0.01)
@click.pass_context
def generate_speech_cmd(ctx, text, output_path, prompt_audio_path, num_steps, t_shift, speed, smooth, duration, rms):
    """依文字與 prompt 生成語音並寫入檔案。"""
    json_out = ctx.obj.get("json_output", False)
    click.echo(do_generate(
        text, output_path,
        prompt_audio_path=prompt_audio_path,
        num_steps=num_steps, t_shift=t_shift, speed=speed, return_smooth=smooth,
        duration=duration, rms=rms,
        json_output=json_out,
    ))


# ---- run (一鍵) ----
@cli.command("run")
@click.argument("text")
@click.argument("ref_audio", type=click.Path(exists=True))
@click.argument("output_path", type=click.Path())
@click.option("--device", type=click.Choice(["cuda", "cpu", "mps"]), default="cuda")
@click.option("--num-steps", type=int, default=4)
@click.option("--t-shift", type=float, default=0.9)
@click.option("--speed", type=float, default=1.0)
@click.option("--smooth", is_flag=True)
@click.option("--duration", type=float, default=5.0)
@click.option("--rms", type=float, default=0.01)
@click.option("--json", "json_output", is_flag=True)
@click.pass_context
def run_cmd(ctx, text, ref_audio, output_path, device, num_steps, t_shift, speed, smooth, duration, rms, json_output):
    """一鍵：載入模型 → encode → generate → 寫入。"""
    json_out = json_output or (ctx.obj or {}).get("json_output", False)
    from cli_anything.luxtts.core import session
    session.set_device(device)
    click.echo(do_load(device=device, json_output=False))
    click.echo(do_encode(ref_audio, duration=duration, rms=rms, json_output=False))
    click.echo(do_generate(
        text, output_path,
        prompt_audio_path=None,
        num_steps=num_steps, t_shift=t_shift, speed=speed, return_smooth=smooth,
        duration=duration, rms=rms,
        json_output=json_out,
    ))


def main():
    cli(obj={})


if __name__ == "__main__":
    main()
