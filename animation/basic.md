Dưới đây là hai prompt tiếng Anh bạn có thể dùng. Prompt 1 dùng khi tạo deck mới, prompt 2 dùng khi thêm animation vào deck đã có.

**Prompt 1: tạo deck kèm animation**

```
Create a [N]-slide PowerPoint deck about [topic] for [audience].

Build requirements (so animations can be applied cleanly):
- Give every object a clear, descriptive name (e.g. "Card 1", "Icon 1", "Stat 360K").
- Group each card (background + icon + text) into a single group.
- Keep the title, kicker, source line and page number as separate, static objects.

Animations (write real native PowerPoint animations into the .pptx, not just a description):
- Transition: Fade on every slide.
- Title, kicker, source line, page number: no animation.
- Big stat numbers: Zoom entrance, 0.4s, one after another.
- Cards / list items: Wipe From Left entrance, 0.4–0.5s, appearing in reading order (top to bottom, left to right).
- Illustrations / diagrams: Wipe From Bottom, 0.7s, before the cards.
- Summary or conclusion bar: Fade, 0.5s, last.
- Closing slide: Fade for the logo and background, Wipe From Bottom for the illustration, then the title, the ask line and the team pill.
- Timing: everything starts automatically (After Previous), no clicks needed. Total animation per slide under 5 seconds.
- Keep it subtle and professional: use only Fade, Wipe and Zoom.

After saving, verify that every animated shape ID exists on its slide, and list the animation order per slide.
```

**Prompt 2: thêm animation vào deck đã có**

```
Open the attached .pptx and add native PowerPoint animations to all slides without changing any content, layout or design.

Rules:
- Scan every slide first and propose the animation sequence per slide, based on reading order.
- Apply Fade transition to all slides.
- Keep titles, kickers, source lines and page numbers static.
- Use only Fade, Wipe (From Left / From Bottom) and Zoom, 0.3–0.7s each.
- Animate whole groups or top-level shapes only; do not target shapes inside groups.
- Pair each card with its icon and text so they appear together as one step.
- Run automatically (After Previous), no clicks.
- Save the result as a new .pptx and summarize the animation order for each slide.
```

**Mẹo dùng**
- Thay các phần trong `[ ]` bằng thông tin của bạn.
- Dòng "write real native PowerPoint animations… not just a description" rất quan trọng. Nếu thiếu, Claude có thể chỉ mô tả hiệu ứng bằng chữ mà không ghi vào file.
- Nếu muốn mỗi bước chờ bạn bấm chuột, đổi "After Previous, no clicks" thành "On Click for each card group".
