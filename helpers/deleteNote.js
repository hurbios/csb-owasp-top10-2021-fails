// usage:
// `node deleteNote.js {noteId} {csrfToken} {csrfCookie}`

async function deleteNote(noteId, csrfToken, csrfCookie) {
  const res = await fetch('http://localhost:8000/todos/note', {
    method: 'DELETE',
    headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': csrfToken,
        'Cookie': `csrftoken=${csrfCookie};`
    },
    body: JSON.stringify({note_id: noteId})
  })
  console.log(res.status)
  console.log(res.statusText)
}

deleteNote(process.argv[2], process.argv[3], process.argv[4])
