/**
 * FormBuilder - Dynamic form generator for PsychoPy components
 *
 * Generates forms dynamically based on component definitions:
 * - Reads parameter metadata from componentDefinitions
 * - Renders appropriate input types (number, text, select, color, etc.)
 * - Groups parameters using ParameterGroup
 * - Handles validation
 * - Updates component properties in real-time
 */

import { useEffect, useRef } from 'react';
import { useForm, Controller } from 'react-hook-form';
import {
  Box,
  Input,
  HStack,
  VStack,
  NativeSelectRoot,
  NativeSelectField,
} from '@chakra-ui/react';
import { Field } from '@/components/ui/field';
import { Checkbox } from '@/components/ui/checkbox';

import { ParameterGroup } from './ParameterGroup';
import {
  componentRegistry,
  getComponentDefaults,
  validateParameterValue,
  type ComponentParameter,
  type ParameterGroup as ParameterGroupType,
} from './componentDefinitions';

interface FormBuilderProps {
  componentType: string;
  initialValues?: Record<string, unknown>;
  onChange: (values: Record<string, unknown>) => void;
}

export function FormBuilder({
  componentType,
  initialValues,
  onChange,
}: FormBuilderProps) {
  const component = componentRegistry.getComponent(componentType);

  if (!component) {
    return (
      <Box p={4} color="red.500">
        Unknown component type: {componentType}
      </Box>
    );
  }

  const defaults = getComponentDefaults(componentType);
  const {
    control,
    watch,
    formState: { errors },
  } = useForm({
    defaultValues: initialValues || defaults,
  });

  // Track if this is the initial mount to avoid calling onChange on load
  const isInitialMountRef = useRef(true);

  // Track previous form values for deep comparison
  const prevFormValuesRef = useRef<Record<string, unknown>>({});

  // Store the latest onChange callback in a ref to avoid recreating the effect
  const onChangeRef = useRef(onChange);
  useEffect(() => {
    onChangeRef.current = onChange;
  }, [onChange]);

  // Watch all form values and call onChange when they change (but skip initial mount)
  const formValues = watch();
  useEffect(() => {
    // Skip the initial mount to prevent infinite loop
    if (isInitialMountRef.current) {
      isInitialMountRef.current = false;
      prevFormValuesRef.current = formValues;
      return;
    }

    // Deep comparison to avoid unnecessary updates when object reference changes
    // but actual values haven't changed (prevents infinite loop)
    if (JSON.stringify(formValues) !== JSON.stringify(prevFormValuesRef.current)) {
      prevFormValuesRef.current = formValues;
      onChangeRef.current(formValues);
    }
  }, [formValues]);

  // Group parameters by group
  const parameterGroups = component.parameterGroups;

  return (
    <Box>
      {/* Render each parameter group */}
      {(['basic', 'appearance', 'timing', 'advanced'] as ParameterGroupType[]).map(
        (groupName) => {
          const groupParams = parameterGroups[groupName];
          if (!groupParams || groupParams.length === 0) return null;

          return (
            <ParameterGroup key={groupName} group={groupName}>
              {groupParams.map((param) => (
                <Controller
                  key={param.name}
                  name={param.name}
                  control={control}
                  rules={{
                    validate: (value) => {
                      const result = validateParameterValue(param, value);
                      return result.valid || result.error || true;
                    },
                  }}
                  render={({ field }) => (
                    <ParameterField
                      param={param}
                      value={field.value}
                      onChange={field.onChange}
                      error={errors[param.name]?.message as string | undefined}
                    />
                  )}
                />
              ))}
            </ParameterGroup>
          );
        }
      )}
    </Box>
  );
}

// ============================================================================
// ParameterField - Renders appropriate input type for each parameter
// ============================================================================

interface ParameterFieldProps {
  param: ComponentParameter;
  value: unknown;
  onChange: (value: unknown) => void;
  error?: string;
}

function ParameterField({ param, value, onChange, error }: ParameterFieldProps) {
  return (
    <Field
      label={param.name}
      helperText={param.description}
      errorText={error}
      invalid={!!error}
      optionalText={!param.required ? '(optional)' : undefined}
    >
      {renderInput(param, value, onChange)}
    </Field>
  );
}

// ============================================================================
// Input Renderers
// ============================================================================

function renderInput(
  param: ComponentParameter,
  value: unknown,
  onChange: (value: unknown) => void
): React.ReactNode {
  switch (param.type) {
    case 'float':
    case 'int':
      return renderNumberInput(param, value as number, onChange);

    case 'str':
      return renderTextInput(param, value as string, onChange);

    case 'bool':
      return renderBooleanInput(param, value as boolean, onChange);

    case 'select':
      return renderSelectInput(param, value as string, onChange);

    case 'color':
      return renderColorInput(param, value as string, onChange);

    case 'tuple':
      return renderTupleInput(param, value as number[], onChange);

    case 'file':
      return renderFileInput(param, value as string, onChange);

    default:
      return (
        <Input
          value={String(value || '')}
          onChange={(e) => onChange(e.target.value)}
          size="sm"
        />
      );
  }
}

function renderNumberInput(
  param: ComponentParameter,
  value: number,
  onChange: (value: unknown) => void
): React.ReactNode {
  const step = param.type === 'int' ? 1 : 0.1;

  return (
    <Input
      type="number"
      value={value || 0}
      onChange={(e) => onChange(parseFloat(e.target.value) || 0)}
      step={step}
      min={param.validation?.min}
      max={param.validation?.max}
      size="sm"
    />
  );
}

function renderTextInput(
  param: ComponentParameter,
  value: string,
  onChange: (value: unknown) => void
): React.ReactNode {
  return (
    <Input
      value={value || ''}
      onChange={(e) => onChange(e.target.value)}
      size="sm"
      minLength={param.validation?.minLength}
      maxLength={param.validation?.maxLength}
    />
  );
}

function renderBooleanInput(
  _param: ComponentParameter,
  value: boolean,
  onChange: (value: unknown) => void
): React.ReactNode {
  return (
    <Checkbox
      checked={value}
      onCheckedChange={(e: any) => onChange(e.checked)}
      size="md"
    />
  );
}

function renderSelectInput(
  param: ComponentParameter,
  value: string,
  onChange: (value: unknown) => void
): React.ReactNode {
  const options = param.validation?.options || [];

  return (
    <NativeSelectRoot size="sm">
      <NativeSelectField
        value={value || ''}
        onChange={(e: any) => onChange(e.target.value)}
      >
        {options.map((option) => (
          <option key={option} value={option}>
            {option}
          </option>
        ))}
      </NativeSelectField>
    </NativeSelectRoot>
  );
}

function renderColorInput(
  _param: ComponentParameter,
  value: string,
  onChange: (value: unknown) => void
): React.ReactNode {
  // Support both hex color picker and text input for color names/RGB tuples
  return (
    <HStack gap={2}>
      <Input
        type="color"
        value={typeof value === 'string' && value.startsWith('#') ? value : '#ffffff'}
        onChange={(e) => onChange(e.target.value)}
        size="sm"
        w="60px"
      />
      <Input
        value={String(value || '')}
        onChange={(e) => onChange(e.target.value)}
        size="sm"
        placeholder="name, hex, or (r,g,b)"
      />
    </HStack>
  );
}

function renderTupleInput(
  _param: ComponentParameter,
  value: number[],
  onChange: (value: unknown) => void
): React.ReactNode {
  const tupleValue = Array.isArray(value) ? value : [0, 0];

  return (
    <HStack gap={2}>
      {tupleValue.map((val, index) => (
        <Input
          key={index}
          type="number"
          value={val}
          onChange={(e) => {
            const newTuple = [...tupleValue];
            newTuple[index] = parseFloat(e.target.value) || 0;
            onChange(newTuple);
          }}
          step={0.1}
          size="sm"
          placeholder={index === 0 ? 'x' : 'y'}
        />
      ))}
    </HStack>
  );
}

function renderFileInput(
  _param: ComponentParameter,
  value: string,
  onChange: (value: unknown) => void
): React.ReactNode {
  return (
    <VStack align="stretch" gap={2}>
      <Input
        type="file"
        onChange={(e) => {
          const file = e.target.files?.[0];
          if (file) {
            // For now, just store the filename
            // TODO: Implement actual file upload in Phase 5
            onChange(file.name);
          }
        }}
        size="sm"
      />
      {value && (
        <Box fontSize="xs" color="gray.600">
          Current: {value}
        </Box>
      )}
    </VStack>
  );
}
