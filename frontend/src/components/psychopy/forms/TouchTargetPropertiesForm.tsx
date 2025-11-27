import { Input, VStack } from "@chakra-ui/react"
import { useEffect, useRef } from "react"
import { useForm } from "react-hook-form"
import type { Node } from "reactflow"
import { useBuilderStore } from "../../../stores/BuilderStore"
import { Checkbox } from "../../ui/checkbox"
import { Field } from "../../ui/field"

interface TouchTargetProperties {
  size_percent: number
  color: string
  success_color: string
  fail_color: string
  tolerance_threshold: number
  tolerance_padding: number
  randomize_position: boolean
}

export const TouchTargetPropertiesForm = ({ node }: { node: Node }) => {
  const { setNodeProps } = useBuilderStore()
  const { register, watch, setValue } = useForm<TouchTargetProperties>({
    defaultValues: {
      size_percent: node.data.size_percent || 90,
      color: node.data.color || "#FFFF00",
      success_color: node.data.success_color || "#00FF00",
      fail_color: node.data.fail_color || "#FF0000",
      tolerance_threshold: node.data.tolerance_threshold || 10,
      tolerance_padding: node.data.tolerance_padding || 20,
      randomize_position: node.data.randomize_position !== false,
    },
  })

  const previousNodeIdRef = useRef(node.id)
  const isInitialMountRef = useRef(true)

  const size_percent = watch("size_percent")
  const color = watch("color")
  const success_color = watch("success_color")
  const fail_color = watch("fail_color")
  const tolerance_threshold = watch("tolerance_threshold")
  const tolerance_padding = watch("tolerance_padding")
  const randomize_position = watch("randomize_position")

  useEffect(() => {
    if (isInitialMountRef.current) {
      isInitialMountRef.current = false
      return
    }

    if (previousNodeIdRef.current === node.id) {
      setNodeProps(node.id, {
        size_percent,
        color,
        success_color,
        fail_color,
        tolerance_threshold,
        tolerance_padding,
        randomize_position,
      })
    }
  }, [
    node.id,
    setNodeProps,
    size_percent,
    color,
    success_color,
    fail_color,
    tolerance_threshold,
    tolerance_padding,
    randomize_position,
  ])

  useEffect(() => {
    if (previousNodeIdRef.current !== node.id) {
      setValue("size_percent", node.data.size_percent || 90)
      setValue("color", node.data.color || "#FFFF00")
      setValue("success_color", node.data.success_color || "#00FF00")
      setValue("fail_color", node.data.fail_color || "#FF0000")
      setValue("tolerance_threshold", node.data.tolerance_threshold || 10)
      setValue("tolerance_padding", node.data.tolerance_padding || 20)
      setValue("randomize_position", node.data.randomize_position !== false)
      previousNodeIdRef.current = node.id
      isInitialMountRef.current = true
    }
  }, [
    node.id,
    node.data.size_percent,
    node.data.color,
    node.data.success_color,
    node.data.fail_color,
    node.data.tolerance_threshold,
    node.data.tolerance_padding,
    node.data.randomize_position,
    setValue,
  ])

  return (
    <VStack gap={4} align="stretch">
      <Field
        label="Initial Size (%)"
        helperText="Target size as percentage of screen (5-100)"
      >
        <Input
          type="number"
          min={5}
          max={100}
          {...register("size_percent", { valueAsNumber: true })}
        />
      </Field>

      <Field label="Default Color" helperText="Color of the target (hex)">
        <Input type="color" {...register("color")} />
      </Field>

      <Field label="Success Color" helperText="Color when touch is correct">
        <Input type="color" {...register("success_color")} />
      </Field>

      <Field label="Fail Color" helperText="Color when touch misses">
        <Input type="color" {...register("fail_color")} />
      </Field>

      <Field
        label="Tolerance Threshold (%)"
        helperText="Size below which tolerance padding is applied"
      >
        <Input
          type="number"
          min={0}
          max={50}
          {...register("tolerance_threshold", { valueAsNumber: true })}
        />
      </Field>

      <Field
        label="Tolerance Padding (px)"
        helperText="Extra touch area for small targets"
      >
        <Input
          type="number"
          min={0}
          max={100}
          {...register("tolerance_padding", { valueAsNumber: true })}
        />
      </Field>

      <Checkbox {...register("randomize_position")}>
        Randomize Position After Each Trial
      </Checkbox>
    </VStack>
  )
}
