FROM nginx:alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY player.html review.html index.html README.md MASTER_SPEC.md SPEC.md FINAL_SCRIPT.md FEEDBACK.md scenes.json versions.json cost.html cost.json claims.html claims.json pipeline.html /usr/share/nginx/html/
COPY scripts/vo.json /usr/share/nginx/html/scripts/
COPY assets/vo-*.wav assets/me.jpg assets/vo.durations.json assets/music.mp3 /usr/share/nginx/html/assets/
COPY assets/media/s02.mp4 assets/media/s13.mp4 assets/media/s15.mp4 assets/media/*.last.jpg assets/media/s*.png /usr/share/nginx/html/assets/media/
COPY transcripts/TnDs2NgqKvk.txt transcripts/TnDs2NgqKvk.srt /usr/share/nginx/html/transcripts/
COPY renders/ /usr/share/nginx/html/renders/
COPY captions/ /usr/share/nginx/html/captions/
COPY docs/ /usr/share/nginx/html/docs/
EXPOSE 8080
CMD ["nginx", "-g", "daemon off;"]
