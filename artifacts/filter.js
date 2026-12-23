const field = document.querySelector('input')
const sections = [...document.querySelectorAll('section[id]')]
const details = document.querySelector('details')
const links = [...document.querySelectorAll('.tools a')]
field.hidden = false
function filter() {
  const terms = field.value.toLowerCase().trim().split(/\s+/)
  for (const section of sections) {
    const rows = [...section.querySelectorAll('.entry,.more a')]
    for (const row of rows) {
      const content = row.innerText || row.textContent
      row.hidden = !terms.every(t => (content + ' ' + (row.href || '')).toLowerCase().includes(t))
    }
    section.hidden = rows.every(row => row.hidden)
  }
  details.open = !!field.value.trim()
  document.querySelector('#empty').hidden = sections.some(s => !s.hidden)
}
field.addEventListener('input', () => {
  filter()
  if (field.closest('.tools').getBoundingClientRect().top <= 0)
    window.scrollBy(0, document.querySelector('.heading').getBoundingClientRect().bottom)
})
for (const link of links) link.addEventListener('click', () => {
  field.value = ''
  filter()
  if (link.hash === '#archive') details.open = true
})
function highlight() {
  const current = sections.filter(s => !s.hidden && s.getBoundingClientRect().top < 155).pop() || sections.find(s => !s.hidden)
  for (const link of links) link.classList.toggle('active', link.hash === '#' + current?.id)
}
window.addEventListener('scroll', highlight, {passive:true})
field.addEventListener('input', highlight)
highlight()
