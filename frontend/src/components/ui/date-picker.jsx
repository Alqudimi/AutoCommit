import React from 'react'
import { Input } from './input'

export const DatePickerWithRange = ({ date, onDateChange }) => {
  const handleFromChange = (e) => {
    onDateChange({
      ...date,
      from: new Date(e.target.value)
    })
  }

  const handleToChange = (e) => {
    onDateChange({
      ...date,
      to: new Date(e.target.value)
    })
  }

  const formatDate = (date) => {
    if (!date) return ''
    return date.toISOString().split('T')[0]
  }

  return (
    <div className="flex space-x-2">
      <Input
        type="date"
        value={formatDate(date.from)}
        onChange={handleFromChange}
        placeholder="From"
      />
      <Input
        type="date"
        value={formatDate(date.to)}
        onChange={handleToChange}
        placeholder="To"
      />
    </div>
  )
}

