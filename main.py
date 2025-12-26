#!/usr/bin/env python
import wave
from google import genai
from google.genai import types


def generate_tts():
	GOOGLE_API_KEY = "AIzaSyAMsd0qhUnq8wRp5zQU7OORJaHj_J3x3vY"
	client = genai.Client(api_key=GOOGLE_API_KEY)

	# TTSテキスト
	tts_text = """
	商品紹介のトーンで読み上げてください：
	「私はGeminiです。音声やテキストを使って、情報をわかりやすく伝えることができます。」
	"""

	# TTS設定
	tts_config = types.GenerateContentConfig(
		response_modalities=["AUDIO"],
		speech_config=types.SpeechConfig(
			voice_config=types.VoiceConfig(
				prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name="Kore")
			)
		),
	)

	# API 呼び出し
	response = client.models.generate_content(
		model="gemini-2.5-flash-preview-tts",
		contents=tts_text,
		config=tts_config,
	)

	# PCM (Pulse Code Modulation) データ取得
	pcm_bytes = response.candidates[0].content.parts[0].inline_data.data

	# WAV形式で保存
	output_wav_path = "output.wav"
	save_pcm_as_wav(output_wav_path, pcm_bytes)

	print(f"TTS generated and saved to: {output_wav_path}")


def save_pcm_as_wav(filename, pcm_bytes, channels=1, rate=24000, sample_width=2):
	with wave.open(filename, "wb") as wf:
		wf.setnchannels(channels)
		wf.setsampwidth(sample_width)
		wf.setframerate(rate)
		wf.writeframes(pcm_bytes)


if __name__ == '__main__':
	generate_tts()