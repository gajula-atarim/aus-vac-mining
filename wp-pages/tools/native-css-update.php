<?php
/*
 * Native pages: rewrites the native CSS blocks (Company, Services,
 * Publications) at the end of site-fixes.css from the repo. Only that CSS
 * block changes; no page content or script is touched. Files sha1-checked;
 * backup first.
 */
$base = 'https://raw.githubusercontent.com/gajula-atarim/aus-vac-mining/e3a553778436f25d6928f24bf2b9b0930a38055d/wp-pages/';
$want = array(
	'company-native/company-native.css'           => 'b15e6d04709e1999656c1b2b364767226ead3866',
	'services-native/services-native.css'         => '3976804ab1b420552855047e2d845b6f86dd04e1',
	'publications-native/publications-native.css' => '421126e489ec4d9afa35c2d82618943fe1cd9ed8',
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
$cssf = get_stylesheet_directory() . '/assets/ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css';
$css  = file_get_contents( $cssf );
$mark = '/* ===== Company page – native Elementor build (Dec 2026) =====';
$p    = strpos( $css, $mark );
if ( false === $p || false === strpos( $css, 'Publications page – native Elementor build' ) ) {
	echo "ABORT: site-fixes.css has no Company/Publications native block\n";
	return;
}
$bk = WP_CONTENT_DIR . '/ausvac-backup-' . gmdate( 'Ymd-His' );
wp_mkdir_p( $bk );
file_put_contents( $bk . '/ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css', $css );
$css = rtrim( substr( $css, 0, $p ) );
file_put_contents( $cssf, $css . "\n" . rtrim( $got['company-native/company-native.css'], "\n" ) . "\n" . rtrim( $got['services-native/services-native.css'], "\n" ) . "\n" . $got['publications-native/publications-native.css'] );
if ( class_exists( '\Elementor\Plugin' ) ) {
	\Elementor\Plugin::$instance->files_manager->clear_cache();
}
do_action( 'litespeed_purge_all' );
echo "backup: $bk\ndone\n";
