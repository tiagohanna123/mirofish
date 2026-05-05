import { describe, it, expect } from 'vitest'
import { mount } from '@vue/test-utils'
import App from '../App.vue'

describe('App.vue', () => {
  it('renders without crashing', () => {
    const wrapper = mount(App, {
      global: {
        stubs: {
          'router-view': true
        }
      }
    })
    expect(wrapper.exists()).toBe(true)
  })

  it('contains a router-view stub', () => {
    const wrapper = mount(App, {
      global: {
        stubs: {
          'router-view': true
        }
      }
    })
    expect(wrapper.html()).toContain('router-view')
  })
})
