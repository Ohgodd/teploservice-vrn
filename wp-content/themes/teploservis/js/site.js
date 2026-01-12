jQuery(function($){
	
	// Меню Свернуть/Развернуть
	// if(document.documentElement.clientWidth <= 1000) {
		$( "header .menu .menu-mob .mob" ).click(function(){
			// $( "header .menu .menu-comp" ).slideToggle(0);
			$('header .menu .menu-comp').toggleClass('active');
			$("header .menu .menu-mob .mob i").toggleClass("fa-bars");
		});
	// };
	
	$(".lazy").slick({
		lazyLoad: 'ondemand',
		infinite: true,
		arrows : false,
		slidesToShow: 4,
		slidesToScroll: 1,
		arrows : false,
		responsive:[
			{
			  breakpoint: 1000,
			  settings: {
				slidesToShow: 3,
				dots: true,
			  }
			},
			{
			  breakpoint: 768,
			  settings: {
				slidesToShow: 2,
				dots: true,
			  }
			},
			{
			  breakpoint: 500,
			  settings: {
				slidesToShow: 1,
				dots: true,
			  }
			},
		]
	});
	
	$(".kachestva").slick({
		rows: 2,
		slidesPerRow: 1,
        lazyLoad: 'ondemand',
        infinite: true,
		arrows : false,
		slidesToShow: 3,
		slidesToScroll: 1,
		responsive:[
			{
			  breakpoint: 950,
			  settings: {
				rows: 1,
				slidesToShow: 2,
				dots: true,
			  }
			},
			{
			  breakpoint: 640,
			  settings: {
				rows: 1,
				slidesToShow: 1,
				dots: true,
				adaptiveHeight: true,
			  }
			},
		]
    });
	
	$(".kachestva-2").slick({
		rows: 2,
		slidesPerRow: 1,
        lazyLoad: 'ondemand',
        infinite: true,
		arrows : false,
		slidesToShow: 4,
		slidesToScroll: 1,
		responsive:[
			{
			  breakpoint: 1280,
			  settings: {
				slidesToShow: 3,
			  }
			},
			{
			  breakpoint: 1000,
			  settings: {
				rows: 1,
				slidesToShow: 3,
				dots: true,
			  }
			},
			{
			  breakpoint: 800,
			  settings: {
				rows: 1,
				slidesToShow: 2,
				dots: true,
			  }
			},
			{
			  breakpoint: 500,
			  settings: {
				rows: 1,
				slidesToShow: 1,
				dots: true,
				adaptiveHeight: true,
			  }
			},
		]
    });
	
	$(".proektirovanie").slick({
		rows: 1,
		slidesPerRow: 1,
        lazyLoad: 'ondemand',
        infinite: true,
		arrows : false,
		slidesToShow: 8,
		slidesToScroll: 1,
		responsive:[
			{
			  breakpoint: 1280,
			  settings: {
				rows: 2,
				slidesToShow: 3,
			  }
			},
			{
			  breakpoint: 600,
			  settings: {
				rows: 1,
				slidesToShow: 3,
				dots: true,
			  }
			},
			{
			  breakpoint: 450,
			  settings: {
				rows: 1,
				slidesToShow: 1,
				dots: true,
			  }
			},
		]
    });
	
});