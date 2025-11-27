import { Input, VStack, NativeSelect, HStack } from "@chakra-ui/react"
import { useEffect, useRef } from "react"
import { useForm } from "react-hook-form"
import type { Node } from "reactflow"
import { useBuilderStore } from "../../../stores/BuilderStore"
import { Field } from "../../ui/field"
import { Checkbox } from "../../ui/checkbox"
import { KeyboardComponentParams } from "../types"

export const KeyboardPropertiesForm = ({ node }: { node: Node }) => {
  const { setNodeProps } = useBuilderStore()

  const defaultValues: KeyboardComponentParams = {
    name: node.data.name || "key_resp",
    startType: node.data.startType || "time (s)",
    startVal: node.data.startVal || 0.0,
    stopType: node.data.stopType || "duration (s)",
    stopVal: node.data.stopVal || "",
    startEstim: node.data.startEstim || "",
    durationEstim: node.data.durationEstim || "",
    saveStartStop: node.data.saveStartStop !== undefined ? node.data.saveStartStop : true,
    syncScreenRefresh: node.data.syncScreenRefresh !== undefined ? node.data.syncScreenRefresh : true,
    disabled: node.data.disabled || false,

    allowedKeys: node.data.allowedKeys || [], // TODO: Handle string vs list
    registerOn: node.data.registerOn || "press",
    forceEndRoutine: node.data.forceEndRoutine !== undefined ? node.data.forceEndRoutine : true,
    discardPrevious: node.data.discardPrevious !== undefined ? node.data.discardPrevious : true,
    store: node.data.store || "last key",
    storeCorrect: node.data.storeCorrect || false,
    correctAns: node.data.correctAns || "",
  }

  const { register, watch, setValue } = useForm<KeyboardComponentParams>({
    defaultValues,
  })

  const previousNodeIdRef = useRef(node.id)
  const isInitialMountRef = useRef(true)
  const values = watch()

  useEffect(() => {
    if (isInitialMountRef.current) {
      isInitialMountRef.current = false
      return
    }

    if (previousNodeIdRef.current === node.id) {
      setNodeProps(node.id, values)
    }
  }, [node.id, setNodeProps, values])

  useEffect(() => {
    if (previousNodeIdRef.current !== node.id) {
      const newDefaults = {
        name: node.data.name || "key_resp",
        startType: node.data.startType || "time (s)",
        startVal: node.data.startVal || 0.0,
        stopType: node.data.stopType || "duration (s)",
        stopVal: node.data.stopVal || "",
        startEstim: node.data.startEstim || "",
        durationEstim: node.data.durationEstim || "",
        saveStartStop: node.data.saveStartStop !== undefined ? node.data.saveStartStop : true,
        syncScreenRefresh: node.data.syncScreenRefresh !== undefined ? node.data.syncScreenRefresh : true,
        disabled: node.data.disabled || false,

        allowedKeys: node.data.allowedKeys || [],
        registerOn: node.data.registerOn || "press",
        forceEndRoutine: node.data.forceEndRoutine !== undefined ? node.data.forceEndRoutine : true,
        discardPrevious: node.data.discardPrevious !== undefined ? node.data.discardPrevious : true,
        store: node.data.store || "last key",
        storeCorrect: node.data.storeCorrect || false,
        correctAns: node.data.correctAns || "",
      }

      Object.entries(newDefaults).forEach(([key, value]) => {
        setValue(key as any, value)
      })

      previousNodeIdRef.current = node.id
      isInitialMountRef.current = true
    }
  }, [node.id, node.data, setValue])

  return (
    <VStack gap={4} align="stretch">
      <Field label="Name">
        <Input {...register("name")} />
      </Field>

      <Field label="Allowed Keys (comma separated)">
        <Input
          {...register("allowedKeys")}
          placeholder="'y','n','left','right','space'"
        // TODO: Convert string to array on change if needed, or handle in store
        />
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

      <Field label="Store">
        <NativeSelect.Root>
          <NativeSelect.Field {...register("store")}>
            <option value="last key">last key</option>
            <option value="first key">first key</option>
            <option value="all keys">all keys</option>
            <option value="nothing">nothing</option>
          </NativeSelect.Field>
        </NativeSelect.Root>
      </Field>

      <Checkbox {...register("forceEndRoutine")}>Force End Routine</Checkbox>
      <Checkbox {...register("storeCorrect")}>Store Correct</Checkbox>

      {watch("storeCorrect") && (
        <Field label="Correct Answer">
          <Input {...register("correctAns")} />
        </Field>
      )}
    </VStack>
  )
}
