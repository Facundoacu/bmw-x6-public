package ar.com.bmw_x6.api_rest_siuguarani.util;

import com.fasterxml.jackson.annotation.JsonInclude;

import lombok.Getter;
import lombok.Setter;

@Getter @Setter
@JsonInclude(JsonInclude.Include.NON_NULL)
public class ApiResponse<T> {
	private Boolean success;
	private T data;
	private String error;
	private String code;
	private Object details;

	public ApiResponse() {
	}

	public ApiResponse(T data) {
		this.success = true;
		this.data = data;
	}

	public ApiResponse(String error, String code, Object details) {
		this.success = false;
		this.error = error;
		this.code = code;
		this.details = details;
	}
}
