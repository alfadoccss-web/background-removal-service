from io import BytesIO

from fastapi import UploadFile
from rembg import remove


class BackgroundRemover:
    @staticmethod
    async def remove_background(file: UploadFile) -> bytes:
        content = await file.read()
        output_data = remove(content)

        if isinstance(output_data, bytes):
            return output_data

        if isinstance(output_data, BytesIO):
            return output_data.getvalue()

        return bytes(output_data)
