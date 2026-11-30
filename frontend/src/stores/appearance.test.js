import { beforeEach, describe, expect, it } from 'vitest'
import { createPinia, setActivePinia } from 'pinia'
import { useAppearanceStore } from './appearance'

describe('appearance', () => {
  beforeEach(() => { localStorage.clear(); setActivePinia(createPinia()) })
  it('toggles theme while preserving the independent skin', () => {
    const store = useAppearanceStore()
    store.apply()
    store.toggleTheme()
    expect(document.documentElement.dataset.theme).toBe('dark')
    expect(document.documentElement.classList.contains('dark')).toBe(true)
    expect(document.documentElement.dataset.skin).toBe('default')
    expect(localStorage.getItem('chat_web.theme')).toBe('dark')
    store.toggleTheme()
    expect(document.documentElement.classList.contains('dark')).toBe(false)
  })
  it('ignores unknown saved themes', () => {
    localStorage.setItem('chat_web.theme', 'untrusted')
    expect(useAppearanceStore().theme).toBe('light')
  })
})
