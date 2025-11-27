import { Box, Input, Text, VStack } from "@chakra-ui/react"
import { useEffect, useRef } from "react"
import { useForm } from "react-hook-form"
import type { Node } from "reactflow"
import { useBuilderStore } from "../../../stores/BuilderStore"
import { Checkbox } from "../../ui/checkbox"
import { Field } from "../../ui/field"

interface TouchTaskControllerProperties {
  timeout_seconds: number
  success_sound: string
  fail_sound: string
  successes_to_progress: number
  size_reduction_percent: number
  min_size_percent: number
  inter_trial_delay: number
  gpio_enabled: boolean
  gpio_pin: number
  gpio_pulse_duration: number
}

export const TouchTaskControllerPropertiesForm = ({ node }: { node: Node }) => {
  const { setNodeProps } = useBuilderStore()
  const { register, watch, setValue } = useForm<TouchTaskControllerProperties>({
    defaultValues: {
      timeout_seconds: node.data.timeout_seconds || 30,
      success_sound: node.data.success_sound || "ding",
      fail_sound: node.data.fail_sound || "alarm",
      successes_to_progress: node.data.successes_to_progress || 10,
      size_reduction_percent: node.data.size_reduction_percent || 10,
      min_size_percent: node.data.min_size_percent || 5,
      inter_trial_delay: node.data.inter_trial_delay || 1.0,
      gpio_enabled: node.data.gpio_enabled !== false,
      gpio_pin: node.data.gpio_pin || 17,
      gpio_pulse_duration: node.data.gpio_pulse_duration || 0.5,
    },
  })

  const previousNodeIdRef = useRef(node.id)
  const isInitialMountRef = useRef(true)

  const timeout_seconds = watch("timeout_seconds")
  const success_sound = watch("success_sound")
  const fail_sound = watch("fail_sound")
  const successes_to_progress = watch("successes_to_progress")
  const size_reduction_percent = watch("size_reduction_percent")
  const min_size_percent = watch("min_size_percent")
  const inter_trial_delay = watch("inter_trial_delay")
  const gpio_enabled = watch("gpio_enabled")
  const gpio_pin = watch("gpio_pin")
  const gpio_pulse_duration = watch("gpio_pulse_duration")

  useEffect(() => {
    if (isInitialMountRef.current) {
      isInitialMountRef.current = false
      return
    }

    if (previousNodeIdRef.current === node.id) {
      setNodeProps(node.id, {
        timeout_seconds,
        success_sound,
        fail_sound,
        successes_to_progress,
        size_reduction_percent,
        min_size_percent,
        inter_trial_delay,
        gpio_enabled,
        gpio_pin,
        gpio_pulse_duration,
      })
    }
  }, [
    node.id,
    setNodeProps,
    timeout_seconds,
    success_sound,
    fail_sound,
    successes_to_progress,
    size_reduction_percent,
    min_size_percent,
    inter_trial_delay,
    gpio_enabled,
    gpio_pin,
    gpio_pulse_duration,
  ])

  useEffect(() => {
    if (previousNodeIdRef.current !== node.id) {
      setValue("timeout_seconds", node.data.timeout_seconds || 30)
      setValue("success_sound", node.data.success_sound || "ding")
      setValue("fail_sound", node.data.fail_sound || "alarm")
      setValue("successes_to_progress", node.data.successes_to_progress || 10)
      setValue("size_reduction_percent", node.data.size_reduction_percent || 10)
      setValue("min_size_percent", node.data.min_size_percent || 5)
      setValue("inter_trial_delay", node.data.inter_trial_delay || 1.0)
      setValue("gpio_enabled", node.data.gpio_enabled !== false)
      setValue("gpio_pin", node.data.gpio_pin || 17)
      setValue("gpio_pulse_duration", node.data.gpio_pulse_duration || 0.5)
      previousNodeIdRef.current = node.id
      isInitialMountRef.current = true
    }
  }, [
    node.id,
    node.data.timeout_seconds,
    node.data.success_sound,
    node.data.fail_sound,
    node.data.successes_to_progress,
    node.data.size_reduction_percent,
    node.data.min_size_percent,
    node.data.inter_trial_delay,
    node.data.gpio_enabled,
    node.data.gpio_pin,
    node.data.gpio_pulse_duration,
    setValue,
  ])

  return (
    <VStack gap={4} align="stretch">
      <Text fontWeight="bold" fontSize="sm" color="gray.600">
        Timing
      </Text>

      <Field
        label="Timeout (seconds)"
        helperText="Time before trial fails (0 = no timeout)"
      >
        <Input
          type="number"
          min={0}
          step={1}
          {...register("timeout_seconds", { valueAsNumber: true })}
        />
      </Field>

      <Field
        label="Inter-trial Delay (s)"
        helperText="Delay between trials"
      >
        <Input
          type="number"
          min={0}
          step={0.1}
          {...register("inter_trial_delay", { valueAsNumber: true })}
        />
      </Field>

      <Text fontWeight="bold" fontSize="sm" color="gray.600" mt={2}>
        Audio Feedback
      </Text>

      <Field
        label="Success Sound"
        helperText="'ding' for built-in tone, or file path"
      >
        <Input {...register("success_sound")} placeholder="ding" />
      </Field>

      <Field
        label="Fail Sound"
        helperText="'alarm' for built-in tone, or file path"
      >
        <Input {...register("fail_sound")} placeholder="alarm" />
      </Field>

      <Text fontWeight="bold" fontSize="sm" color="gray.600" mt={2}>
        Difficulty Progression
      </Text>

      <Field
        label="Successes to Progress"
        helperText="Correct touches before difficulty increases"
      >
        <Input
          type="number"
          min={1}
          {...register("successes_to_progress", { valueAsNumber: true })}
        />
      </Field>

      <Field
        label="Size Reduction (%)"
        helperText="How much to shrink target per level"
      >
        <Input
          type="number"
          min={1}
          max={50}
          {...register("size_reduction_percent", { valueAsNumber: true })}
        />
      </Field>

      <Field
        label="Minimum Size (%)"
        helperText="Smallest target size"
      >
        <Input
          type="number"
          min={1}
          max={50}
          {...register("min_size_percent", { valueAsNumber: true })}
        />
      </Field>

      <Text fontWeight="bold" fontSize="sm" color="gray.600" mt={2}>
        GPIO Settings
      </Text>

      <Checkbox {...register("gpio_enabled")}>Enable GPIO Output</Checkbox>

      {gpio_enabled && (
        <Box pl={4} borderLeft="2px" borderColor="blue.200">
          <VStack gap={3} align="stretch">
            <Field label="GPIO Pin" helperText="BCM pin number for motor/feeder">
              <Input
                type="number"
                min={0}
                max={27}
                {...register("gpio_pin", { valueAsNumber: true })}
              />
            </Field>

            <Field
              label="Pulse Duration (s)"
              helperText="How long to pulse GPIO on success"
            >
              <Input
                type="number"
                min={0.1}
                max={5}
                step={0.1}
                {...register("gpio_pulse_duration", { valueAsNumber: true })}
              />
            </Field>
          </VStack>
        </Box>
      )}
    </VStack>
  )
}
