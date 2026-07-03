from flask import Blueprint, render_template, url_for, flash, redirect, request
from flask_login import login_required, current_user
from livebeat import db
from livebeat.models import Comment, Event
from livebeat.forms import CommentForm

comments = Blueprint('comments', __name__)

@comments.route("/event/<int:event_id>/comment", methods=['GET', 'POST'])
@login_required
def add_comment(event_id):
    event = Event.query.get_or_404(event_id)
    form = CommentForm()
    if form.validate_on_submit():
        comment = Comment(
            content=form.content.data,
            rating=form.rating.data,
            user_id=current_user.id,
            event_id=event.id
        )
        db.session.add(comment)
        db.session.commit()
        flash('Your comment has been added!', 'success')
        return redirect(url_for('events.event_detail', event_id=event.id))
    return render_template('add_comment.html', title='Add Comment', form=form, event=event)

@comments.route("/comment/<int:comment_id>/update", methods=['GET', 'POST'])
@login_required
def update_comment(comment_id):
    comment = Comment.query.get_or_404(comment_id)
    
    if comment.user_id != current_user.id:
        flash('You can only edit your own comments', 'danger')
        return redirect(url_for('events.event_detail', event_id=comment.event_id))
    
    form = CommentForm(obj=comment)
    if form.validate_on_submit():
        comment.content = form.content.data
        comment.rating = form.rating.data
        db.session.commit()
        flash('Your comment has been updated!', 'success')
        return redirect(url_for('events.event_detail', event_id=comment.event_id))
    
    return render_template('add_comment.html', title='Edit Comment', form=form, event=comment.event)

@comments.route("/comment/<int:comment_id>/delete", methods=['POST'])
@login_required
def delete_comment(comment_id):
    comment = Comment.query.get_or_404(comment_id)
    
    if comment.user_id != current_user.id:
        flash('You can only delete your own comments', 'danger')
        return redirect(url_for('events.event_detail', event_id=comment.event_id))
    
    event_id = comment.event_id
    db.session.delete(comment)
    db.session.commit()
    flash('Your comment has been deleted!', 'success')
    return redirect(url_for('events.event_detail', event_id=event_id))