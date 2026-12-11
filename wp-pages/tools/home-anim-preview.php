<?php
/*
 * Home native preview: Elementor Entrance Animations instead of the
 * ausvac-home.js scroll-in. Updates the two preview pages only
 * (home-native-preview and header-footer-native-preview), writes the site-fixes
 * file (Home block gains the motion tuning) and ausvac-home.js (it no longer
 * re-animates cards that have an Elementor animation; the live Home has none,
 * so it behaves as before). Live pages and templates are NOT touched.
 * Files sha1-checked against the repo and the live versions; backup first.
 */
$base = 'https://raw.githubusercontent.com/gajula-atarim/aus-vac-mining/c4ea5f245c7511766503a18867f57f8af03129d3/wp-pages/';
$want = array(
	'home-native/data.json'                                         => 'eff575e1733d84c89f5919999ce51492d0932203',
	'header-footer-native/preview.json'                             => '83dd4ecbdfbba118ee4024f2adb98989a9c4b141',
	'theme/assets/ausvac-home.js'                                   => 'f9252dd877b5b679fb4a3160e7bf2a3bd42cfea5',
	'theme/assets/ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css' => '10efceb81fc73885a92419617cba0f4c035c8ed9',
);
$got = array();
foreach ( $want as $f => $sh ) {
	$r = wp_remote_get( $base . $f, array( 'timeout' => 60 ) );
	$b = is_wp_error( $r ) ? '' : wp_remote_retrieve_body( $r );
	if ( sha1( $b ) !== $sh ) {
		echo "ABORT: sha1 mismatch for $f\n";
		return;
	}
	$got[ $f ] = $b;
}
$dir   = get_stylesheet_directory() . '/assets/';
$files = array(
	'ausvac-home.js'                                   => array( 'd73c78ca4dd09e9c4a4bbc08d80bae7ff5e8d3cf', 'theme/assets/ausvac-home.js' ),
	'ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css' => array( '49b1dade2876502f23ebf47c354acf7c45986eab', 'theme/assets/ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css' ),
);
foreach ( $files as $f => $x ) {
	if ( sha1_file( $dir . $f ) !== $x[0] ) {
		echo "ABORT: live $f is not the expected version (" . sha1_file( $dir . $f ) . ")\n";
		return;
	}
}
$pages = array( 'home-native-preview' => 'home-native/data.json', 'header-footer-native-preview' => 'header-footer-native/preview.json' );
$ids   = array();
foreach ( $pages as $slug => $f ) {
	$p = get_page_by_path( $slug );
	if ( ! $p ) {
		echo "ABORT: preview page $slug not found\n";
		return;
	}
	$ids[ $slug ] = $p->ID;
}
$bk = WP_CONTENT_DIR . '/ausvac-backup-' . gmdate( 'Ymd-His' );
wp_mkdir_p( $bk );
foreach ( $files as $f => $x ) {
	copy( $dir . $f, $bk . '/' . $f );
	file_put_contents( $dir . $f, $got[ $x[1] ] );
	echo "$f now sha1 " . sha1_file( $dir . $f ) . "\n";
}
foreach ( $pages as $slug => $f ) {
	file_put_contents( $bk . '/' . $slug . '.json', get_post_meta( $ids[ $slug ], '_elementor_data', true ) );
	update_post_meta( $ids[ $slug ], '_elementor_data', wp_slash( $got[ $f ] ) );
	echo "$slug updated (id {$ids[$slug]})\n";
}
if ( class_exists( '\Elementor\Plugin' ) ) {
	\Elementor\Plugin::$instance->files_manager->clear_cache();
}
do_action( 'litespeed_purge_all' );
echo "backup: $bk\ndone\n";
