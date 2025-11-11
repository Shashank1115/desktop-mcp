# server/orchestrator.py
from agent import planner
from agent_tools import tool_manager
from typing import List, Dict, Optional
import re
import json

def run_command(command: str, history: Optional[List[Dict[str, str]]] = None):
    """
    Takes a command, generates a plan, and executes it with a retry loop and advanced parameter resolution.
    """
    max_retries = 3
    attempts = 0
    original_command = command
    
    while attempts < max_retries:
        print(f"\n--- Attempt {attempts + 1} ---")
        
        plan = planner.generate_plan(command, history)
        
        if isinstance(plan, dict) and "error" in plan:
            return {"plan": plan, "result": plan["error"]}
        
        if not isinstance(plan, list):
            plan = [plan]

        print(f"Generated Plan: {plan}")
        results = []
        step_outputs = {}
        has_failed = False

        for i, step in enumerate(plan):
            tool_name = step.get("tool_name")
            parameters = step.get("parameters", {})
            
            if not tool_name:
                result = f"Step {i+1} Error: Planner did not specify a tool."
                results.append(result)
                step_outputs[i + 1] = result
                has_failed = True
                break

            # --- DEBUGGING: Parameter Resolution Logic ---
            print(f"\n-- Resolving Step {i+1}: {tool_name} --")
            resolved_params = {}
            for key, value in parameters.items():
                print(f"DEBUG: Original param: {key} = '{value}'")
                if isinstance(value, str) and "output_of_step_" in value:
                    placeholders = re.findall(r"(output_of_step_(\d+)(\[\d+\])?)", value)
                    new_value = value
                    for full_placeholder, step_num, index_str in placeholders:
                        try:
                            step_index = int(step_num)
                            output = step_outputs.get(step_index)
                            print(f"DEBUG: Found placeholder '{full_placeholder}'. Output of step {step_index} is: {output}")

                            if index_str and isinstance(output, list):
                                item_index = int(index_str.strip('[]'))
                                resolved_item = output[item_index]
                                new_value = new_value.replace(full_placeholder, str(resolved_item))
                                print(f"DEBUG: Replaced with indexed item: '{resolved_item}'")
                            else:
                                new_value = new_value.replace(full_placeholder, str(output))
                                print(f"DEBUG: Replaced with full output.")
                        except (ValueError, IndexError, TypeError) as e:
                             print(f"DEBUG: Error resolving placeholder: {e}")
                             pass
                    resolved_params[key] = new_value
                else:
                    resolved_params[key] = value
                print(f"DEBUG: Resolved param: {key} = '{resolved_params.get(key)}'")
            
            # Execute tool
            if tool_name == "direct_answer":
                result = resolved_params.get("answer_text", "I don't have a specific answer.")
            else:
                result = tool_manager.execute_tool(tool_name, resolved_params)

            step_outputs[i + 1] = result
            
            if tool_name != "direct_answer":
                results.append(f"Step {i+1} ({tool_name}): {result}")
            else:
                 results.append(result)

            if isinstance(result, str) and result.lower().startswith("error:"):
                has_failed = True
                command = f"My original goal was: '{original_command}'. My last plan failed. The failed step was '{tool_name}' which returned the error: '{result}'. Please create a new, corrected plan."
                history = None
                break
        
        if not has_failed:
            print("Plan executed successfully.")
            return {"plan": plan, "result": "\n".join(results)}

        attempts += 1
    
    final_error_message = f"Failed to execute the command after {max_retries} attempts. Last error: {results[-1]}"
    return {"plan": plan, "result": final_error_message}