import { Input, VStack, NativeSelect, HStack } from "@chakra-ui/react"
import { useEffect, useRef } from "react"
import { useForm } from "react-hook-form"
import type { Node } from "reactflow"
import { useBuilderStore } from "../../../stores/BuilderStore"
import { Field } from "../../ui/field"
import { TextComponentParams } from "../types"

export const TextPropertiesForm = ({ node }: { node: Node }) => {
  const { setNodeProps } = useBuilderStore()

  const defaultValues: TextComponentParams = {
    name: node.data.name || "text",
    startType: node.data.startType || "time (s)",
    startVal: node.data.startVal || 0.0,
    stopType: node.data.stopType || "duration (s)",
    stopVal: node.data.stopVal || 1.0,
    startEstim: node.data.startEstim || "",
    durationEstim: node.data.durationEstim || "",
    saveStartStop: node.data.saveStartStop !== undefined ? node.data.saveStartStop : true,
    syncScreenRefresh: node.data.syncScreenRefresh !== undefined ? node.data.syncScreenRefresh : true,
    disabled: node.data.disabled || false,

    units: node.data.units || "from exp settings",
    color: node.data.color || "white",
    colorSpace: node.data.colorSpace || "rgb",
    pos: node.data.pos || [0, 0],
    ori: node.data.ori || 0,
    opacity: node.data.opacity,
    contrast: node.data.contrast || 1,

    text: node.data.text || "Hello World",
    font: node.data.font || "Arial",
    letterHeight: node.data.letterHeight || 0.05,
    wrapWidth: node.data.wrapWidth,
    flip: node.data.flip || "None",
    languageStyle: node.data.languageStyle || "LTR",
    draggable: node.data.draggable || false,
  }

  const { register, watch, setValue, getValues } = useForm<TextComponentParams>({
    defaultValues,
  })

  // Track the current node ID to detect when selection changes
  const previousNodeIdRef = useRef(node.id)
  // Track if this is the initial mount to avoid calling setNodeProps on load
  const isInitialMountRef = useRef(true)

  // Watch all fields
  const values = watch()

  // Update store when fields change
  useEffect(() => {
    // Skip the initial mount - don't call setNodeProps with default values
    if (isInitialMountRef.current) {
      isInitialMountRef.current = false
      return
    }

    // Only update store if this is the same node (user is editing)
    if (previousNodeIdRef.current === node.id) {
      // We need to be careful not to overwrite the position if it's being updated by the canvas
      // But here we are updating the data based on form changes.
      // Ideally, we should merge.
      setNodeProps(node.id, values)
    }
  }, [node.id, setNodeProps, values])

  // Update form when node selection changes to a different node
  useEffect(() => {
    if (previousNodeIdRef.current !== node.id) {
      // Reset form with new node data
      const newDefaults = {
        name: node.data.name || "text",
        startType: node.data.startType || "time (s)",
        startVal: node.data.startVal || 0.0,
        stopType: node.data.stopType || "duration (s)",
        stopVal: node.data.stopVal || 1.0,
        startEstim: node.data.startEstim || "",
        durationEstim: node.data.durationEstim || "",
        saveStartStop: node.data.saveStartStop !== undefined ? node.data.saveStartStop : true,
        syncScreenRefresh: node.data.syncScreenRefresh !== undefined ? node.data.syncScreenRefresh : true,
        disabled: node.data.disabled || false,

        units: node.data.units || "from exp settings",
        color: node.data.color || "white",
        colorSpace: node.data.colorSpace || "rgb",
        pos: node.data.pos || [0, 0],
        ori: node.data.ori || 0,
        opacity: node.data.opacity,
        contrast: node.data.contrast || 1,

        text: node.data.text || "Hello World",
        font: node.data.font || "Arial",
        letterHeight: node.data.letterHeight || 0.05,
        wrapWidth: node.data.wrapWidth,
        flip: node.data.flip || "None",
        languageStyle: node.data.languageStyle || "LTR",
        draggable: node.data.draggable || false,
      }

      Object.entries(newDefaults).forEach(([key, value]) => {
        setValue(key as any, value)
      })

      previousNodeIdRef.current = node.id
      isInitialMountRef.current = true
    }
  }, [node.id, node.data, setValue])

  // Update form position fields when the node is dragged (position changes for the same node)
  useEffect(() => {
    if (previousNodeIdRef.current === node.id) {
      const currentPos = getValues("pos")
      const currentX = currentPos?.[0]
      const currentY = currentPos?.[1]

      // Check if external position update (from canvas drag) is different from form state
      // Note: node.position is the source of truth for canvas position
      if (node.position.x !== currentX || node.position.y !== currentY) {
        setValue("pos", [node.position.x, node.position.y])
      }
    }
  }, [node.position.x, node.position.y, node.id, setValue, getValues])


  return (
    <VStack gap={4} align="stretch">
      <Field label="Name">
        <Input {...register("name")} />
      </Field>

      <Field label="Text Content">
        <Input {...register("text")} />
      </Field>

      <HStack>
        <Field label="Start Type">
          <NativeSelect.Root>
            <NativeSelect.Field {...register("startType")}>
              <option value="time (s)">time (s)</option>
              <option value="frame N">frame N</option>
              <option value="condition">condition</option>
            </NativeSelect.Field>
          </NativeSelect.Root>
        </Field>
        <Field label="Start Value">
          <Input {...register("startVal")} />
        </Field>
      </HStack>

      <HStack>
        <Field label="Stop Type">
          <NativeSelect.Root>
            <NativeSelect.Field {...register("stopType")}>
              <option value="duration (s)">duration (s)</option>
              <option value="duration (frames)">duration (frames)</option>
              <option value="time (s)">time (s)</option>
              <option value="frame N">frame N</option>
              <option value="condition">condition</option>
            </NativeSelect.Field>
          </NativeSelect.Root>
        </Field>
        <Field label="Stop Value">
          <Input {...register("stopVal")} />
        </Field>
      </HStack>

      <Field label="Color">
        <Input {...register("color")} />
      </Field>

      <Field label="Letter Height">
        <Input type="number" step={0.01} {...register("letterHeight", { valueAsNumber: true })} />
      </Field>

      <HStack>
        <Field label="Position X">
          <Input
            type="number"
            step={0.01}
            value={watch("pos")[0]}
            onChange={(e) => {
              const val = parseFloat(e.target.value);
              setValue("pos", [isNaN(val) ? 0 : val, watch("pos")[1]]);
            }}
          />
        </Field>
        <Field label="Position Y">
          <Input
            type="number"
            step={0.01}
            value={watch("pos")[1]}
            onChange={(e) => {
              const val = parseFloat(e.target.value);
              setValue("pos", [watch("pos")[0], isNaN(val) ? 0 : val]);
            }}
          />
        </Field>
      </HStack>

      {/* Add more fields as needed for other parameters */}
    </VStack>
  )
}
