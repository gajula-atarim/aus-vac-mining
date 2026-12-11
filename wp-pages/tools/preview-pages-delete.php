<?php
/*
 * Permanently delete the five native-preview pages that the final swap moved
 * to the Trash (IDs 112-116). Only these posts are touched, and only if each
 * one is a page, is in the Trash, and its slug is the expected preview slug.
 * Nothing else in the Trash is deleted.
 */
$expect = array(
	112 => 'company-native-preview',
	113 => 'services-native-preview',
	114 => 'publications-native-preview',
	115 => 'home-native-preview',
	116 => 'header-footer-native-preview',
);
$bad = array();
foreach ( $expect as $id => $slug ) {
	$p = get_post( $id );
	if ( ! $p ) {
		$bad[] = "$id not found";
	} elseif ( 'page' !== $p->post_type || 'trash' !== $p->post_status || 0 !== strpos( $p->post_name, $slug ) ) {
		$bad[] = "$id is not the trashed $slug (type {$p->post_type}, status {$p->post_status}, slug {$p->post_name})";
	}
}
if ( $bad ) {
	echo "ABORT (nothing deleted):\n  " . implode( "\n  ", $bad ) . "\n";
	return;
}
foreach ( $expect as $id => $slug ) {
	$title = get_the_title( $id );
	echo "$id $slug ($title): " . ( wp_delete_post( $id, true ) ? 'deleted' : 'DELETE FAILED' ) . "\n";
}
foreach ( array( 36, 75, 76, 77, 78 ) as $id ) {
	echo "live page $id: " . get_post_status( $id ) . ' ' . get_permalink( $id ) . "\n";
}
echo "done\n";
