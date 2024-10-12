$.ajax({
    type: 'POST',
    url: '/api/upload', // point to server-side URL
    dataType: "json",
    cache: false,
    contentType: false,
    processData: false,
    headers: headers,
    data: form_data,
    success: function (response) { // display success response
      console.log("successssssssssssss")
    },
    error: function (response) {
      console.log("NOPEEEEEE")
    }
  });