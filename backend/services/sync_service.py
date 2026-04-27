def sync_scenes_to_frames(scenes: list[dict], subtitles: list[dict], fps: int) -> list[dict]:
    """
    Converte índices de legendas em frames exatos.
    Claude aponta o índice. O código faz a matemática.
    """
    subtitle_map = {s["index"]: s for s in subtitles}
    synced_scenes = []
    
    for i, scene in enumerate(scenes):
        start_idx = scene["start_index"]
        
        # Próxima cena define o fim desta
        if i + 1 < len(scenes):
            end_idx = scenes[i + 1]["start_index"]
            end_subtitle = subtitle_map.get(end_idx)
            end_time = end_subtitle["start"] if end_subtitle else subtitles[-1]["end"]
        else:
            end_time = subtitles[-1]["end"]
        
        start_subtitle = subtitle_map.get(start_idx)
        start_time = start_subtitle["start"] if start_subtitle else 0.0
        
        # Segundos -> frames (código não erra conta)
        start_frame = round(start_time * fps)
        end_frame = round(end_time * fps)
        duration_frames = max(1, end_frame - start_frame)
        
        synced_scenes.append({
            **scene,
            "id": f"scene_{i}",
            "start_frame": start_frame,
            "end_frame": end_frame,
            "duration_frames": duration_frames,
            "start_time": start_time,
            "end_time": end_time,
        })
    
    return synced_scenes