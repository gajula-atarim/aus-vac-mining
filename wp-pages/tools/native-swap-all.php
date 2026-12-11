<?php
/*
 * Final swap: the live pages and header/footer templates get the native
 * Elementor builds shown on the previews. Only _elementor_data changes, on the
 * same post IDs, so slugs, URLs, menus and the front-page setting stay as they are.
 * Every check runs before anything is written: repo files sha1-checked, each
 * preview page must hold exactly the repo build, each live page must still be
 * the old build. Old data is backed up; preview pages are then moved to the
 * Trash (recoverable).
 */
$base = 'https://raw.githubusercontent.com/gajula-atarim/aus-vac-mining/44781aa75fac60bb95387627567c41319636ec48/wp-pages/';
$want = array(
	'company-native/data.json'               => '12afb8cd874f1dc34a3c397723c9806afba3c3eb',
	'services-native/data.json'              => '2d8853789552319e606c371ac61e20c3eeb98332',
	'publications-native/data.json'          => '87bcc7e07a4ea7b4ed6fd02521f1732e970c9ca6',
	'home-native/data.json'                  => 'eff575e1733d84c89f5919999ce51492d0932203',
	'home-native/live-tree.json'             => '2abd9bb221c3962242541740b6fdf9b7c86b4bc2',
	'header-footer-native/header.json'       => '5f622035e30bf192b27821f4a0a783f447927cae',
	'header-footer-native/footer.json'       => '224de791daad7a3ea0fdf6d0bc6f59fbad5a474a',
	'header-footer-native/live-header.json'  => 'f82653db2f202f49cc054971ebe5656fd1621148',
	'header-footer-native/live-footer.json'  => 'a92b70277faabf16c723dac90387f2128ce25491',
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
function avs_ids( $els, &$out ) {
	foreach ( (array) $els as $e ) {
		if ( isset( $e['id'] ) ) {
			$out[] = $e['id'];
		}
		if ( ! empty( $e['elements'] ) ) {
			avs_ids( $e['elements'], $out );
		}
	}
}
/* target => [ new data file, preview slug or null, old-build check ] */
$jobs = array(
	75 => array( 'company-native/data.json', 'company-native-preview', array( 'ids' => array( '7b24c9d', 'e53ed3d', '95d380d', 'e883f3e', 'e3418cc' ) ) ),
	76 => array( 'services-native/data.json', 'services-native-preview', array( 'ids' => array( 'c32d6f6', 'e59eac9', '1faed24', '86ff3cf', 'e62812f', 'cdae0f4', '1a438a9', '33621ec' ) ) ),
	77 => array( 'publications-native/data.json', 'publications-native-preview', array( 'ids' => array( '23817f7', 'f047a5a', 'bddfbeb', '1c95b49' ) ) ),
	36 => array( 'home-native/data.json', 'home-native-preview', array( 'same' => 'home-native/live-tree.json' ) ),
	37 => array( 'header-footer-native/header.json', null, array( 'same' => 'header-footer-native/live-header.json' ) ),
	38 => array( 'header-footer-native/footer.json', null, array( 'same' => 'header-footer-native/live-footer.json' ) ),
);
$bad = array();
if ( (int) get_option( 'page_on_front' ) !== 36 ) {
	$bad[] = 'front page is not 36';
}
$slugs = array();
foreach ( $jobs as $pid => $j ) {
	$post = get_post( $pid );
	if ( ! $post ) {
		$bad[] = "post $pid missing";
		continue;
	}
	$slugs[ $pid ] = $post->post_name;
	$live = json_decode( get_post_meta( $pid, '_elementor_data', true ), true );
	if ( isset( $j[2]['ids'] ) ) {
		$ids = array();
		avs_ids( $live, $ids );
		$miss = array_diff( $j[2]['ids'], $ids );
		if ( $miss ) {
			$bad[] = "post $pid is not the old build (missing " . implode( ',', $miss ) . ')';
		}
	} elseif ( $live != json_decode( $got[ $j[2]['same'] ], true ) ) {
		$bad[] = "post $pid differs from the old build copy";
	}
	if ( $j[1] ) {
		$pv = get_page_by_path( $j[1] );
		if ( ! $pv ) {
			$bad[] = "preview {$j[1]} missing";
		} elseif ( json_decode( get_post_meta( $pv->ID, '_elementor_data', true ), true ) != json_decode( $got[ $j[0] ], true ) ) {
			$bad[] = "preview {$j[1]} is not the repo build";
		}
	}
}
$hf = get_page_by_path( 'header-footer-native-preview' );
if ( ! $hf ) {
	$bad[] = 'preview header-footer-native-preview missing';
}
if ( $bad ) {
	echo "ABORT (nothing changed):\n  " . implode( "\n  ", $bad ) . "\n";
	return;
}
$bk = WP_CONTENT_DIR . '/ausvac-backup-' . gmdate( 'Ymd-His' );
wp_mkdir_p( $bk );
foreach ( $jobs as $pid => $j ) {
	file_put_contents( $bk . "/elementor-$pid.json", get_post_meta( $pid, '_elementor_data', true ) );
}
foreach ( $jobs as $pid => $j ) {
	update_post_meta( $pid, '_elementor_edit_mode', 'builder' );
	update_post_meta( $pid, '_elementor_data', wp_slash( $got[ $j[0] ] ) );
	delete_post_meta( $pid, '_elementor_element_cache' );
	$now = json_decode( get_post_meta( $pid, '_elementor_data', true ), true ) == json_decode( $got[ $j[0] ], true );
	echo "post $pid (" . get_post( $pid )->post_name . '): ' . ( $now ? 'native build live' : 'WRITE CHECK FAILED' ) . ' | slug ' . ( get_post( $pid )->post_name === $slugs[ $pid ] ? 'unchanged' : 'CHANGED' ) . "\n";
}
$trashed = array();
foreach ( array( 'company-native-preview', 'services-native-preview', 'publications-native-preview', 'home-native-preview', 'header-footer-native-preview' ) as $s ) {
	$pv = get_page_by_path( $s );
	if ( $pv && wp_trash_post( $pv->ID ) ) {
		$trashed[] = $s;
	}
}
if ( class_exists( '\Elementor\Plugin' ) ) {
	\Elementor\Plugin::$instance->files_manager->clear_cache();
}
do_action( 'litespeed_purge_all' );
foreach ( array( 36, 75, 76, 77 ) as $pid ) {
	echo 'url: ' . get_permalink( $pid ) . "\n";
}
echo 'previews moved to Trash: ' . implode( ', ', $trashed ) . "\nbackup: $bk\ndone\n";
