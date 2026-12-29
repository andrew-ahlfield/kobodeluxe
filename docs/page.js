// Points the big button at the visitor's own system, and runs the clip. Without
// this script the button goes to the three downloads and the poster shows.
(() => {
  const ua = navigator.userAgent
  const phone = /Android|iPhone|iPad|Mobile/.test(ua) || (/Mac/.test(ua) && navigator.maxTouchPoints > 1)
  const id = phone ? null : /Windows/.test(ua) ? 'windows' : /Mac/.test(ua) ? 'macos' : /Linux|X11/.test(ua) && !/CrOS/.test(ua) ? 'linux' : null
  const note = document.getElementById('get-note')
  if (id) {
    const card = document.getElementById(id)
    const get = document.getElementById('get')
    card.classList.add('yours')
    get.textContent = `Download for ${card.querySelector('h3').textContent}`
    get.href = card.querySelector('.button').href
    note.innerHTML = 'Free and open source. <a></a>'
    const help = note.querySelector('a')
    help.href = `#${id}`
    help.textContent = id === 'linux' ? 'How to install it' : 'What to do about the security warning'
  } else if (phone) {
    note.textContent = 'It runs on a computer: Windows, macOS, or Linux. Free and open source.'
  }

  const clip = document.getElementById('clip')
  const pause = document.getElementById('pause')
  const label = () => { pause.textContent = clip.paused ? 'Play' : 'Pause' }
  pause.hidden = false
  pause.addEventListener('click', () => { clip.paused ? clip.play() : clip.pause() })
  clip.addEventListener('play', label)
  clip.addEventListener('pause', label)
  label()
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) clip.play().catch(() => {})
})()
